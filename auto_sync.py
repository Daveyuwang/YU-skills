"""Explicit publication and unattended fast-forward updates for YU Skills."""
import contextlib
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from urllib.parse import unquote, urlsplit

import sync

HOME = Path.home() / ".yu-skills/auto"
CONFIG = HOME / "config.json"
RESULT = HOME / "last.json"
JOURNAL = HOME / "pending.json"
MANIFESTS = (".codex-plugin/plugin.json", ".claude-plugin/plugin.json")
SHARED = ("docs/personal-defaults.md", "skills", "personal/skills", *MANIFESTS)


def read(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def save(path, data):
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as tmp:
        json.dump(data, tmp, ensure_ascii=False, indent=2)
        tmp.write("\n")
    os.replace(tmp.name, path)


@contextlib.contextmanager
def exclusive():
    with (HOME / "sync.lock").open("a+b") as lock:
        lock.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise ValueError("Another YU sync is running. No changes made.") from None
        yield


def git(*args, timeout=20):
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GCM_INTERACTIVE="Never")
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY"):
        env.pop(key, None)
    if "GIT_SSH_COMMAND" not in env:
        env["GIT_SSH_COMMAND"] = "ssh -o BatchMode=yes -o ConnectTimeout=5"
    p = subprocess.run(["git", *args], cwd=sync.ROOT, env=env, stdin=subprocess.DEVNULL,
                       text=True, encoding="utf-8", errors="replace", capture_output=True, timeout=timeout)
    if p.returncode:
        if args[0] in ("fetch", "push"):
            raise ValueError(f"git {args[0]} failed. Check connectivity, access or remote changes. "
                             "No force push. Local files retained.")
        raise ValueError(f"git {args[0]} failed. {p.stderr.strip()[:300]}")
    return p.stdout.rstrip("\n")


def checkout(config):
    if Path(git("rev-parse", "--show-toplevel")).resolve() != sync.ROOT or git("branch", "--show-current") != "main":
        raise ValueError("Use the root checkout on main.")
    source = git("remote", "get-url", "origin")
    if not (re.fullmatch(r"(https://github\.com/|git@github\.com:)Daveyuwang/YU-skills(\.git)?", source, re.I)
            or Path(source).is_absolute() and (config or Path(source).is_dir())):
        raise ValueError("Expected the YU-skills origin or an absolute local Git remote.")
    if config and (config["root"] != str(sync.ROOT) or config["origin"] != source):
        raise ValueError("Checkout or origin changed. Check the saved automatic sync settings.")
    return source


def clean():
    if git("status", "--porcelain", "-uno") or git("ls-files", "--others", "--exclude-standard", "--", *SHARED):
        raise ValueError("Local edits detected. Publish or reconcile them before updating.")
    for name in ("MERGE_HEAD", "rebase-apply", "rebase-merge", "CHERRY_PICK_HEAD", "REVERT_HEAD"):
        if (sync.ROOT / git("rev-parse", "--git-path", name)).exists():
            raise ValueError("Finish the current Git operation before syncing.")


def remote():
    git("fetch", "--no-tags", "origin", "refs/heads/main:refs/remotes/origin/main", timeout=10)
    return git("rev-parse", "refs/remotes/origin/main")


def validate():
    if any((sync.ROOT / p).is_symlink() for p in (*SHARED, "personal")):
        raise ValueError("Refusing linked configuration sources.")
    versions = [read(sync.ROOT / path).get("version", "") for path in MANIFESTS]
    if versions[0] != versions[1] or not re.fullmatch(r"\d+\.\d+\.\d+", versions[0]):
        raise ValueError("Plugin versions must match and use major.minor.patch.")
    defaults = sync.DEFAULTS.read_text(encoding="utf-8")
    if not defaults.startswith(sync.HEADING + "\n") or sync.END in defaults or defaults.count(sync.HEADING) != 1:
        raise ValueError("Invalid shared instructions.")
    for folder in (sync.ROOT / "skills", sync.PERSONAL):
        entries = [p for p in folder.iterdir() if p.is_dir()]
        if not entries or any(p.is_symlink() for p in folder.rglob("*")):
            raise ValueError(f"Missing skills or linked paths in {folder}.")
        for directory in entries:
            body = (directory / "SKILL.md").read_text(encoding="utf-8")
            header = body.split("\n---\n", 1)
            if (len(header) != 2 or not body.startswith("---\n")
                    or f"name: {directory.name}" not in header[0].splitlines()
                    or "\ndescription:" not in header[0] or not header[1].strip()):
                raise ValueError(f"Malformed skill: {directory.name}")
            for guide in directory.rglob("*.md"):
                for link in re.findall(r"\]\(([^)\s]+)\)", guide.read_text(encoding="utf-8")):
                    url = urlsplit(link)
                    if not url.scheme and not url.netloc and url.path:
                        file = (guide.parent / unquote(url.path)).resolve()
                        if not file.is_relative_to(directory.resolve()) or not file.exists():
                            raise ValueError(f"Broken skill link in {guide}: {link}")
    return versions[0]


def verify(agents):
    for agent in agents:
        if any(before != after for _, before, after in sync.target_files(agent)):
            raise ValueError(f"{agent} instructions or skills have local changes. Reconcile them first.")
        if not sync.plugin(agent, True):
            raise ValueError(f"{agent} plugin differs from the checkout. Check local edits or installation.")


def changes(agents):
    return [(path, old, new) for a in agents for path, old, new in sync.target_files(a) if old != new]


def restore(journal):
    # Restore only files we wrote. Leave subsequent edits for manual resolution.
    head = git("rev-parse", "HEAD")
    if head != journal["before"]:
        if head != journal["after"] or git("branch", "--show-current") != "main":
            raise ValueError("Checkout changed during the update. Inspect pending.json before recovery.")
        clean()
        git("reset", "--keep", journal["before"])
    for row in journal["files"]:
        path = Path(row["path"])
        current = path.read_bytes() if path.exists() else None
        old = Path(row["backup"]).read_bytes() if row["backup"] else None
        if current == old:
            continue
        if digest(current) != row["new"]:
            raise ValueError(f"Concurrent edit preserved at {path}. Inspect pending.json.")
        sync.apply_file(path, current or b"", old)
    # A publisher may have installed the candidate for testing before publishing.
    # Those profiles were already current and were never written by us.
    changed = [a for a in journal["agents"] if a not in journal.get("preinstalled", [])]
    for agent in changed:
        sync.plugin(agent, False, local=True)
    verify(changed)
    if journal.get("publishing"):
        # Put the unpublished edits back in the index for the author to correct.
        git("cherry-pick", "--no-commit", journal["after"])
    JOURNAL.unlink()


def digest(data):
    return hashlib.sha256(data).hexdigest() if data is not None else None


def update(agents, background):
    clean()
    before = git("rev-parse", "HEAD")
    after = remote()
    if before == after:
        if not background:
            verify(agents)
        return f"Current at {before[:10]}"
    if git("merge-base", before, after) != before:
        raise ValueError("Local main is ahead or diverged. Resolve or publish it first.")
    verify(agents)
    paths = {p: old for a in agents for p, old, _ in sync.target_files(a)}
    transaction(agents, before, after, paths, publishing=False)
    return f"Updated {before[:10]} to {after[:10]}. Verified {', '.join(agents)}."


def transaction(agents, before, after, paths, *, publishing, preinstalled=()):
    journal = dict(before=before, after=after, agents=agents, publishing=publishing,
                   preinstalled=preinstalled, files=[])
    save(JOURNAL, journal)
    try:
        if not publishing:
            git("merge", "--ff-only", "--no-overwrite-ignore", after)
        clean()
        if git("rev-parse", "HEAD") != after:
            raise ValueError("Unexpected revision after update.")
        previous = json.loads(git("show", f"{before}:{MANIFESTS[0]}"))["version"]
        version = validate()
        if git("diff", "--name-only", before, after, "--", "skills"):
            if tuple(map(int, version.split("."))) <= tuple(map(int, previous.split("."))):
                raise ValueError("The skill update needs a newer plugin version.")
        pending = [agent for agent in agents if agent not in preinstalled]
        files = changes(pending)
        for path, old, new in files:
            # A new native skill can add paths unknown to the previous revision.
            if (path not in paths and path.exists()) or old != paths.get(path, b""):
                raise ValueError(f"Unexpected profile change at {path}")
            backup = None
            if path.exists():
                folder = HOME.parent / "backups"
                folder.mkdir(exist_ok=True, mode=0o700)
                with tempfile.NamedTemporaryFile(dir=folder, prefix="rollback-", suffix=path.name, delete=False) as tmp:
                    tmp.write(old)
                    backup = tmp.name
            journal["files"].append(dict(path=str(path), backup=backup, new=digest(new)))
        save(JOURNAL, journal)
        for agent in pending:
            sync.plugin(agent, False, local=True)
        for path, old, new in files:
            sync.apply_file(path, old, new, backup=False)
        verify(agents)
        JOURNAL.unlink()
    except Exception as cause:
        try:
            restore(journal)
        except Exception as rollback:
            raise ValueError(f"Update failed ({cause}). Recovery incomplete: {rollback}") from cause
        raise ValueError(f"Rolled back to {before[:10]}: {cause}") from cause


def publish(agents, message):
    """Publish shared source only. Never stage anything from a client profile."""
    if not message.strip():
        raise ValueError("Give the change a commit message.")
    if git("remote", "get-url", "--push", "--all", "origin") != git("remote", "get-url", "origin"):
        raise ValueError("Unexpected push destination.")
    base = remote()
    if git("rev-parse", "HEAD") != base:
        raise ValueError("Local main differs from origin/main. Resolve or push pending commits first.")
    if git("ls-files", "--others", "--exclude-standard", "--", *SHARED):
        raise ValueError("Review and git add new shared files explicitly before publishing.")
    names = git("diff", "--name-only", "-z", "HEAD").rstrip("\0").split("\0")
    if not names[0]:
        raise ValueError("No shared source edits to publish.")
    if any(name not in SHARED and not name.startswith(("skills/", "personal/skills/")) for name in names):
        raise ValueError("Unrelated tracked edits present. Separate them from the shared changes.")
    version = validate()
    if any(n.startswith("skills/") for n in names):
        major, minor, patch = map(int, version.split("."))
        previous = json.loads(git("show", f"HEAD:{MANIFESTS[0]}"))["version"]
        if previous == version:
            for manifest in MANIFESTS:
                path = sync.ROOT / manifest
                data = read(path)
                data["version"] = f"{major}.{minor}.{patch + 1}"
                save(path, data)
        elif (major, minor, patch) <= tuple(map(int, previous.split("."))):
            raise ValueError("Choose a newer plugin version.")
    # Match one *complete* revision per client. Never mix old defaults and new skills.
    preinstalled = [a for a in agents if not changes([a]) and sync.plugin(a, True)]
    with tempfile.TemporaryDirectory() as tmp:
        archive = Path(tmp) / "previous.zip"
        git("archive", "--format=zip", "-o", str(archive), base, "--", *SHARED)
        with zipfile.ZipFile(archive) as z:
            z.extractall(tmp)
        original = sync.ROOT, sync.DEFAULTS, sync.PERSONAL
        try:
            sync.ROOT = Path(tmp)
            sync.DEFAULTS = sync.ROOT / SHARED[0]
            sync.PERSONAL = sync.ROOT / "personal/skills"
            pending = [a for a in agents if a not in preinstalled]
            verify(pending)
            paths = {p: old for a in pending for p, old, _ in sync.target_files(a)}
        finally:
            sync.ROOT, sync.DEFAULTS, sync.PERSONAL = original
    git("add", "-u", "--", *SHARED)
    git("diff", "--cached", "--check")
    git("commit", "-m", message, "--", *SHARED)
    clean()
    commit = git("rev-parse", "HEAD")
    transaction(agents, base, commit, paths, publishing=True, preinstalled=preinstalled)
    git("push", "origin", f"{commit}:refs/heads/main", timeout=60)
    return f"Published {commit[:10]} and verified {', '.join(agents)}."


def run(args):
    import startup
    config = read(CONFIG)
    agent = args.agent or config.get("agent", "codex")
    agents = sync.agents(agent)
    if args.status:
        print(json.dumps(dict(enabled=bool(config), agent=agent, root=config.get("root"),
                              revision=git("rev-parse", "HEAD"), recovery=JOURNAL.exists(),
                              last=read(RESULT)), ensure_ascii=False, indent=2))
        return 0
    if args.background and not config:
        return 0
    with exclusive():
        if args.disable_auto_sync:
            if config:
                startup.disable(config)
                CONFIG.unlink()
            print("Automatic sync disabled. Installed profiles kept.")
            return 0
        origin = checkout(config)
        if config and agent != config["agent"] and not args.enable_auto_sync:
            raise ValueError(f"Use the configured target --agent {config['agent']}.")
        if JOURNAL.exists():
            restore(read(JOURNAL))
            raise ValueError("Recovered interrupted update. Retry to install the newer revision.")
        if args.enable_auto_sync:
            clean()
            validate()
            for a in agents:
                for path, old, new in changes([a]):
                    if old and (path.name == "SKILL.md" or sync.HEADING.encode() in old
                                or (a == "antigravity" and path.name != "AGENTS.md")):
                        raise ValueError(f"Existing managed edits at {path}. Reconcile before enabling.")
                sync.plugin(a, False, local=True)
                for path, old, new in changes([a]):
                    sync.apply_file(path, old, new)
            verify(agents)
            startup.enable(agent, origin)
            return 0
        result = (publish(agents, args.publish) if args.publish is not None
                  else update(agents, args.background))
        record("ok", result)
        if not args.background:
            print(result)
    return 0


def record(status, message):
    save(RESULT, dict(time=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                      status=status, message=message[:500]))


def dispatch(args):
    try:
        HOME.mkdir(parents=True, exist_ok=True, mode=0o700)
        result = run(args)
    except (OSError, ValueError, subprocess.SubprocessError, KeyError, RuntimeError) as err:
        if not args.status:
            with contextlib.suppress(OSError):
                record("error", str(err))
        print(f"YU sync: {err}", file=sys.stderr)
        result = 1
    finally:
        if args.launch:
            import startup
            startup.open_app()
    return 0 if args.background else result
