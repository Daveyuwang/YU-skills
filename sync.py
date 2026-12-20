#!/usr/bin/env python3
"""Apply the checked-out YU defaults and skills to the selected user profiles."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
if __name__ == "__main__" and ROOT == (Path.home() / ".yu-skills/auto").resolve():
    # The login task and session hook run a local copy of the reviewed updater.
    settings = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    os.environ.update(settings["env"])
    os.environ["PATH"] = os.pathsep.join([*settings["folders"], os.environ.get("PATH", os.defpath)])
    ROOT = Path(settings["root"])
    if ROOT.is_dir():
        os.chdir(ROOT)
DEFAULTS = ROOT / "docs/personal-defaults.md"
PERSONAL = ROOT / "personal/skills"
PLUGIN = "yu-skills@yu-workflows"
HEADING = "## YU's workflow defaults"
END = "<!-- end yu-skills -->"
# Only retire the exact superseded English-only copy. Preserve local revisions.
OLD_EN = "92437356f36bc32fbf076e8bf11de3600a05d74332f6d558e22d9938c6e268af"


def merge(text, defaults):
    """Replace just the YU section, including pre-marker releases."""
    newline = "\r\n" if "\r\n" in text else "\n"
    section = defaults.strip().replace("\n", newline)
    block = section + newline + END
    starts = list(re.finditer(r"(?m)^" + re.escape(HEADING) + r"[ \t]*\r?$", text))
    if len(starts) > 1 or text.count(END) > 1 or (END in text and not starts):
        raise ValueError("Ambiguous YU sections. Keep one YU heading and retry.")
    if not starts:
        prefix = text.rstrip("\r\n") + newline * 2 if text else ""
        return prefix + block + newline
    start = starts[0].start()
    if END in text:
        end = text.index(END, start) + len(END)
        if re.search(r"(?m)^#{1,2}[ \t]", text[start + len(HEADING):end]):
            raise ValueError("Unexpected section inside the YU block. Check its end marker.")
    elif text.startswith(section, start):
        end = start + len(section)
    else:
        # Older releases ended at the next peer heading or the end of the file.
        tail = text[start + len(HEADING):]
        boundary = re.search(r"(?m)^#{1,2}[ \t]", tail)
        body = tail[:boundary.start()] if boundary else tail
        # Local notes can follow the final line without a heading.
        endings = list(re.finditer(r"(?m)^.*(?:such as ARIS\.|defaults apply to those calls\.|machine.s Codex and Claude Code\.)[ \t]*\r?$", body))
        end = start + len(HEADING) + len((body[:endings[-1].end()] if endings else body).rstrip())
    return text[:start] + block + text[end:]


def home_for(agent):
    if agent == "antigravity":
        return (Path.home() / ".gemini/config").resolve()
    key = "CODEX_HOME" if agent == "codex" else "CLAUDE_CONFIG_DIR"
    return Path(os.environ.get(key) or Path.home() / ("." + agent)).expanduser().resolve()


def antigravity_files(skills):
    """Track only files from this checkout, leaving unrelated skills and notes alone."""
    record = Path.home() / ".yu-skills/antigravity.json"
    previous = record.read_bytes() if record.exists() else b""
    managed = json.loads(previous) if previous else {}
    source = ROOT / "skills"
    files = {}
    for path in source.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Linked skill source: {path}")
        if path.is_file() and "__pycache__" not in path.parts and path.name != ".DS_Store":
            files[path.relative_to(source).as_posix()] = path.read_bytes()
    if not files or not isinstance(managed, dict):
        raise ValueError("Check Antigravity skill sources and installation record.")

    def digest(data):
        return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()

    for name in sorted(files.keys() | managed.keys()):
        target = skills / name
        if target.resolve() != target or not target.is_relative_to(skills) or ".." in Path(name).parts:
            raise ValueError(f"Unexpected Antigravity path: {target}")
        old = target.read_bytes() if target.exists() else b""
        new = files.get(name)
        if new is None:
            if not target.exists():
                continue
            if digest(old) != managed[name]:
                raise ValueError(f"Preserving edited retired skill file: {target}")
        elif target.exists() and digest(old) == digest(new):
            new = old
        yield target, old, new
    hashes = {name: digest(data) for name, data in files.items()}
    yield record, previous, (json.dumps(hashes, sort_keys=True, indent=2) + "\n").encode()


def target_files(agent):
    home = home_for(agent)
    if agent == "codex":
        override = home / "AGENTS.override.md"
        instructions = override if override.is_file() and override.read_bytes().strip() else home / "AGENTS.md"
        skills = Path.home() / ".agents/skills"
    elif agent == "antigravity":
        instructions = home / "AGENTS.md"
        skills = home / "skills"
        yield from antigravity_files(skills)
    else:
        instructions = home / "CLAUDE.md"
        skills = home / "skills"
    old = instructions.read_bytes() if instructions.exists() else b""
    bom = b"\xef\xbb\xbf" if old.startswith(b"\xef\xbb\xbf") else b""
    new = merge(old.decode("utf-8-sig"), DEFAULTS.read_text(encoding="utf-8"))
    yield instructions, old, bom + new.encode("utf-8")
    for src in sorted(PERSONAL.glob("*/SKILL.md")):
        target = skills / src.relative_to(PERSONAL)
        old = target.read_bytes() if target.exists() else b""
        new = src.read_bytes()
        yield target, old, old if old.replace(b"\r\n", b"\n") == new.replace(b"\r\n", b"\n") else new
    legacy = skills / "anti-defensive-writing-en/SKILL.md"
    if legacy.is_file():
        old = legacy.read_bytes()
        normalized = legacy.read_text(encoding="utf-8-sig").strip().encode()
        if hashlib.sha256(normalized).hexdigest() == OLD_EN:
            yield legacy, old, None
        else:
            print(f"Kept independent English skill at {legacy}")


def apply_file(path, old, new, *, backup=True):
    if path.is_symlink() or (path.parent.is_symlink() and path.name == "SKILL.md"):
        raise ValueError(f"Preserving linked file. Check its source first: {path}")
    if (path.read_bytes() if path.exists() else b"") != old:
        raise ValueError(f"Changed during sync: {path}. Retry.")
    if path.exists() and backup:
        folder = Path.home() / ".yu-skills/backups"
        folder.mkdir(parents=True, exist_ok=True, mode=0o700)
        with tempfile.NamedTemporaryFile(dir=folder, prefix=path.parent.name + "-", suffix="-" + path.name,
                                         delete=False) as backup:
            backup.write(old)
        print(f"Backup: {backup.name}")
    if new is None:
        path.unlink()
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(new)
    try:
        if path.exists():
            shutil.copymode(path, tmp.name)
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def executable(agent):
    exe = os.getenv(agent.upper() + "_BIN") or shutil.which(agent)
    if exe:
        return exe
    if agent == "codex" and sys.platform == "win32":
        cmd = """$app = Get-AppxPackage OpenAI.Codex | Select-Object -First 1
if ($app) { Join-Path $app.InstallLocation 'app/resources/codex.exe' }
else { Get-Process codex -ErrorAction SilentlyContinue | Where-Object Path | Select-Object -First 1 -ExpandProperty Path }"""
        path = subprocess.run(["powershell.exe", "-NoProfile", "-Command", cmd],
                              capture_output=True, text=True).stdout.strip()
        if path and Path(path).is_file():
            return path
        folder = Path(os.environ["LOCALAPPDATA"]) / "OpenAI/Codex/bin"
        if paths := list(folder.glob("*/codex.exe")):
            return str(max(paths, key=lambda p: p.stat().st_mtime))
    if agent == "codex" and sys.platform == "darwin":
        for name in ("Codex", "ChatGPT"):
            bundled = Path("/Applications") / (name + ".app") / "Contents/Resources/codex"
            if bundled.is_file():
                return str(bundled)
    raise ValueError(f"Install {agent} CLI or set {agent.upper()}_BIN to the executable.")


def plugin(agent, check, *, local=False):
    if agent == "antigravity":
        # Native skills are installed and verified through target_files().
        return True
    exe = executable(agent)
    codex = agent == "codex"
    home = home_for(agent)
    version = json.loads((ROOT / f".{agent}-plugin/plugin.json").read_text(encoding="utf-8"))["version"]

    def run(*args):
        p = subprocess.run([exe, "plugin", *args], cwd=ROOT, capture_output=True,
                           encoding="utf-8", errors="replace", timeout=120)
        if p.returncode:
            raise ValueError(f"{agent} plugin {' '.join(args)}: {p.stderr or p.stdout}")
        if "--json" in args:
            return json.loads(p.stdout)

    def installed():
        # Avoid waiting for unrelated remote marketplaces on a populated profile.
        data = run("list", "--json", "--marketplace", "yu-workflows") if codex else run("list", "--json")
        items = data["installed"] if codex else data
        return next((x for x in items if x.get("pluginId", x.get("id")) == PLUGIN
                     and x.get("scope", "user") == "user"), None)

    def matches(item):
        if not item or not item["enabled"] or item["version"] != version:
            return False
        path = home / "plugins/cache/yu-workflows/yu-skills" / version if codex else Path(item["installPath"])

        def files(root):
            return {p.relative_to(root): p.read_bytes().replace(b"\r\n", b"\n")
                    for p in (root / "skills").rglob("*") if p.is_file() and "__pycache__" not in p.parts}
        return files(ROOT) == files(path)

    if not home.exists():
        if check:
            return False
        home.mkdir(parents=True)
    item = installed()
    if matches(item) and not local:
        return True
    if check:
        return False
    data = run("marketplace", "list", "--json")
    markets = data["marketplaces"] if codex else data
    market = next((m for m in markets if m["name"] == "yu-workflows"), None)
    if local and market:
        path = Path(market["root" if codex else "installLocation"])
        if path.resolve() != ROOT:
            raise ValueError(f"{agent}: use the registered local marketplace checkout at {path}")
        if matches(item):
            return True
    if not market:
        run("marketplace", "add", str(ROOT))
    else:
        source = Path(market["root" if codex else "installLocation"])
        if source.resolve() != ROOT:
            url = subprocess.run(["git", "-C", str(source), "remote", "get-url", "origin"],
                                 capture_output=True, text=True).stdout.strip()
            if not re.fullmatch(r"(https://github\.com/|git@github\.com:)Daveyuwang/YU-skills(\.git)?", url, re.I):
                raise ValueError(f"yu-workflows points to {source}. Run sync from that checkout or resolve the conflict.")
            run("marketplace", "upgrade" if codex else "update", "yu-workflows")
    if codex:
        run("add", PLUGIN)
    else:
        run("update" if item else "install", PLUGIN, "--scope", "user")
        if item and not item["enabled"]:
            run("enable", PLUGIN, "--scope", "user")
    if not matches(installed()):
        raise ValueError(f"{agent} plugin does not match this checkout (v{version}). Check the marketplace source.")
    return True


def agents(agent):
    if agent == "all":
        return ["codex", "claude", "antigravity"]
    return ["codex", "claude"] if agent == "both" else [agent]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--agent", choices=["codex", "claude", "antigravity", "both", "all"],
                        help="both selects Codex and Claude Code, all also includes Antigravity")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--check", action="store_true", help="Report differences without applying updates")
    mode.add_argument("--enable-auto-sync", action="store_true", help="Install login, Codex launch and session updates")
    mode.add_argument("--disable-auto-sync", action="store_true", help="Remove automatic triggers and launcher")
    mode.add_argument("--update", action="store_true", help="Fast-forward main and verify local profiles")
    mode.add_argument("--status", action="store_true", help="Show last update and local revision")
    mode.add_argument("--publish", metavar="MESSAGE", help="Commit and push shared source edits on main")
    mode.add_argument("--launch", action="store_true", help="Update before opening the Codex desktop app")
    mode.add_argument("--background", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    if any((args.enable_auto_sync, args.disable_auto_sync, args.update, args.status,
            args.publish is not None, args.launch, args.background)):
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        sys.modules["sync"] = sys.modules[__name__]
        import auto_sync
        return auto_sync.dispatch(args)
    ok = True
    for agent in agents(args.agent or "codex"):
        try:
            changes = [row for row in target_files(agent) if row[1] != row[2]]
            ready = plugin(agent, args.check)
            for path, old, new in changes:
                print(f"{agent}: {path}")
                if not args.check:
                    apply_file(path, old, new)
            if not ready or any(old != new for _, old, new in target_files(agent)):
                print(f"{agent}: out of sync" + (" (plugin differs)" if not ready else ""))
                ok = False
            else:
                package = "native YU skills" if agent == "antigravity" else PLUGIN
                print(f"{agent}: verified defaults, personal skills and {package}")
        except (ValueError, OSError, subprocess.SubprocessError, KeyError) as exc:
            print(f"{agent}: {exc}", file=sys.stderr)
            ok = False
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
