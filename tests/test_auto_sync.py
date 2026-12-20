import json
import os
from pathlib import Path
import plistlib
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import auto_sync
import startup
import sync


class Triggers(unittest.TestCase):
    def test_hook_and_mac_launcher_round_trip(self):
        with tempfile.TemporaryDirectory(prefix="YU launch ") as tmp:
            root = Path(tmp)
            hooks = root / "hooks.json"
            keep = {"hooks": {"SessionStart": [{"hooks": [{"command": "existing"}]}], "Stop": []}}
            hooks.write_text(json.dumps(keep))
            entry = {"matcher": "startup", "hooks": [{"command": "new"}]}
            with patch.object(Path, "home", return_value=root):
                startup.hook(hooks, None, entry)
                data = json.loads(hooks.read_text())
                data["hooks"]["SessionStart"].reverse()
                hooks.write_text(json.dumps(data))
                startup.hook(hooks, entry, entry)
                self.assertEqual(json.loads(hooks.read_text()), data)
                startup.hook(hooks, entry, None)
                self.assertEqual(json.loads(hooks.read_text()), keep)
            with patch.object(startup, "PLIST", root / "test.plist"), patch.object(
                    startup, "MAC_APP", root / "test.command"):
                command = [sys.executable, "-I", str(root / "A user's script.py")]
                startup.mac(command, False)
                record = plistlib.loads(startup.PLIST.read_bytes())
                self.assertEqual(record["ProgramArguments"], command + ["--background"])
                self.assertTrue(record["RunAtLoad"])
                self.assertIn("--launch", startup.MAC_APP.read_text())
                if sys.platform == "darwin":
                    subprocess.run(["plutil", "-lint", startup.PLIST], check=True)
                    subprocess.run(["sh", "-n", startup.MAC_APP], check=True)
                startup.mac(command, True)
                self.assertFalse(startup.MAC_APP.exists())
                self.assertFalse(startup.PLIST.exists())

    def test_lock_rejects_concurrent_run(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(auto_sync, "HOME", Path(tmp)):
            with auto_sync.exclusive(), self.assertRaises(ValueError), auto_sync.exclusive():
                self.fail("overlapping sync")


@unittest.skipUnless(os.getenv("YU_TEST_CLI") == "1", "requires both installed CLIs")
class TwoDevices(unittest.TestCase):
    def git(self, folder, *args):
        result = subprocess.run(["git", *args], cwd=folder, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout.strip()

    def invoke(self, home, *args, expected=0, inject=None, installed=False):
        root = home / "YU skills"
        env = dict(os.environ, HOME=str(home), USERPROFILE=str(home), CODEX_HOME=str(home / ".codex"),
                   CLAUDE_CONFIG_DIR=str(home / ".claude"), PYTHONUTF8="1")
        cmd = [sys.executable, "-B"]
        if inject:
            cmd += ["-c", "import sys, sync, startup, auto_sync\n" + inject + "\nsys.exit(sync.main())"]
        elif installed:
            cmd += ["-I", str(home / ".yu-skills/auto/sync.py")]
        else:
            cmd += [str(root / "sync.py")]
        result = subprocess.run([*cmd, *args], env=env, cwd=root, capture_output=True,
                                encoding="utf-8", errors="replace", timeout=180)
        self.assertEqual(result.returncode, expected, f"{args}\n{result.stdout}\n{result.stderr}")
        return result.stdout + result.stderr

    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="YU sync pair ")
        self.addCleanup(folder.cleanup)
        root = Path(folder.name)
        self.a, self.b = root / "desktop", root / "laptop"
        self.remote = root / "origin.git"
        self.git(root, "init", "--bare", "-b", "main", str(self.remote))
        a = self.a / "YU skills"
        a.mkdir(parents=True)
        for name in [".agents", ".codex-plugin", ".claude-plugin", "skills", "personal", "assets"]:
            shutil.copytree(sync.ROOT / name, a / name, ignore=shutil.ignore_patterns("__pycache__"))
        for name in ["sync.py", "auto_sync.py", "startup.py", ".gitignore"]:
            shutil.copy2(sync.ROOT / name, a)
        (a / "docs").mkdir()
        shutil.copy2(sync.DEFAULTS, a / "docs")
        self.git(a, "init", "-b", "main")
        self.git(a, "remote", "add", "origin", str(self.remote))
        self.identity(a)
        self.git(a, "add", ".")
        self.git(a, "commit", "-m", "seed")
        self.git(a, "push", "-u", "origin", "main")
        self.b.mkdir()
        self.git(self.b, "clone", str(self.remote), "YU skills")
        self.identity(self.b / "YU skills")
        for home in (self.a, self.b):
            self.invoke(home, "--agent", "all", "--enable-auto-sync",
                        inject=None if sys.platform == "darwin" else "startup.platform_setup = lambda *a, **kw: None")

    def identity(self, root):
        self.git(root, "config", "user.name", "Sync Test")
        self.git(root, "config", "user.email", "test@example.invalid")
        self.git(root, "config", "commit.gpgsign", "false")

    def test_publish_after_local_preview_preserves_conflicts_and_rollback(self):
        root = self.a / "YU skills"
        base = self.git(root, "rev-parse", "HEAD")
        defaults = root / "docs/personal-defaults.md"
        profile = self.a / ".codex/AGENTS.md"
        before = profile.read_bytes()
        with defaults.open("a", encoding="utf-8") as f:
            f.write("\nPreview defaults.\n")
        with (root / "skills/zoom-out/SKILL.md").open("a", encoding="utf-8") as f:
            f.write("\nPreview skill.\n")
        for path in auto_sync.MANIFESTS:
            manifest = root / path
            data = json.loads(manifest.read_text(encoding="utf-8"))
            data["version"] = "99.0.0"
            manifest.write_text(json.dumps(data), encoding="utf-8")
        self.invoke(self.a, "--agent", "codex")
        preview = profile.read_bytes()
        self.assertIn(b"Preview defaults", preview)
        # The new plugin with the old instructions matches neither complete revision.
        profile.write_bytes(before)
        self.assertIn("plugin differs", self.invoke(self.a, "--publish", "Mixed", expected=1))
        profile.write_bytes(preview)
        failure = """
verify = auto_sync.verify
def simulate(agents):
    verify(agents)
    if b'Preview defaults' in (sync.home_for('claude') / 'CLAUDE.md').read_bytes():
        raise ValueError('late preview failure')
auto_sync.verify = simulate
"""
        self.assertIn("Rolled back", self.invoke(self.a, "--publish", "Preview", inject=failure, expected=1))
        self.assertEqual(self.git(root, "rev-parse", "HEAD"), base)
        self.assertEqual(self.git(self.remote, "rev-parse", "main"), base)
        self.assertEqual(profile.read_bytes(), preview)
        self.assertNotIn(b"Preview defaults", (self.a / ".claude/CLAUDE.md").read_bytes())
        self.invoke(self.a, "--agent", "codex", "--check")
        self.invoke(self.a, "--agent", "all")
        self.invoke(self.a, "--publish", "Publish all previews")
        self.invoke(self.b, "--update")
        self.invoke(self.b, "--agent", "all", "--check")
        self.assertIn(b"Preview defaults", (self.b / ".codex/AGENTS.md").read_bytes())

    def test_two_way_startup_conflict_offline_and_rollback(self):
        a, b = self.a / "YU skills", self.b / "YU skills"
        defaults = Path("docs/personal-defaults.md")
        skill = Path("skills/zoom-out/SKILL.md")
        user = self.b / ".codex/AGENTS.md"
        original = user.read_bytes()
        with (a / defaults).open("a", encoding="utf-8") as f:
            f.write("\nFrom desktop.\n")
        self.invoke(self.a, "--publish", "Shared preferences")
        user.write_bytes(original.replace(b"ARIS.", b"ARIS. Local edit."))
        self.assertIn("local changes", self.invoke(self.b, "--update", expected=1))
        self.assertIn(b"Local edit", user.read_bytes())
        user.write_bytes(original)
        with (b / defaults).open("a", encoding="utf-8") as f:
            f.write("unpublished local change")
        self.assertIn("Local edits", self.invoke(self.b, "--update", expected=1))
        self.assertIn("differs", self.invoke(self.b, "--publish", "race", expected=1))
        self.git(b, "restore", str(defaults))
        entry = json.loads((self.b / ".codex/hooks.json").read_text())["hooks"]["SessionStart"][0]
        shell = shutil.which("bash")
        if os.name == "nt":
            shell = str(Path(os.environ["ProgramFiles"]) / "Git/bin/bash.exe")
        subprocess.run([shell, "-c", entry["hooks"][0]["command"]], check=True, cwd=self.b,
                       env=dict(os.environ, HOME=str(self.b), USERPROFILE=str(self.b)), timeout=120)
        self.assertIn(b"From desktop", user.read_bytes())
        self.assertIn(b"From desktop", (self.b / ".claude/CLAUDE.md").read_bytes())
        self.assertIn(b"From desktop", (self.b / ".gemini/config/AGENTS.md").read_bytes())
        self.invoke(self.b, "--update")
        with (b / skill).open("a", encoding="utf-8") as f:
            f.write("\nFrom laptop.\n")
        extra = Path("skills/zoom-out/references/extra.md")
        (b / extra).write_text("New file", encoding="utf-8")
        self.git(b, "add", str(extra))
        self.invoke(self.b, "--publish", "Improve a skill")
        self.invoke(self.a, "--update")
        self.assertIn("From laptop", (a / skill).read_text(encoding="utf-8"))
        self.assertEqual((self.a / ".gemini/config" / extra).read_bytes(), b"New file")
        self.invoke(self.a, "--agent", "all", "--check")
        previous = self.git(b, "rev-parse", "HEAD")
        self.git(a, "rm", str(extra))
        for path in (skill, defaults):
            with (a / path).open("a", encoding="utf-8") as f:
                f.write("\nNext version.\n")
        failure = """
verify = auto_sync.verify
def simulate(agents):
    verify(agents)
    if b'Next version' in (sync.home_for('codex') / 'AGENTS.md').read_bytes():
        raise ValueError('late failure')
auto_sync.verify = simulate
"""
        self.assertIn("Rolled back", self.invoke(self.a, "--publish", "Reject this version",
                                                 expected=1, inject=failure))
        self.assertEqual(self.git(self.remote, "rev-parse", "main"), previous)
        self.assertEqual(self.git(a, "rev-parse", "HEAD"), previous)
        self.assertIn("Next version", (a / skill).read_text(encoding="utf-8"))
        self.assertTrue((self.a / ".gemini/config" / extra).exists())
        self.invoke(self.a, "--publish", "Both plugin and defaults")
        self.assertIn("Rolled back", self.invoke(self.b, "--update", expected=1, inject=failure))
        self.assertEqual(self.git(b, "rev-parse", "HEAD"), previous)
        self.assertNotIn(b"Next version", user.read_bytes())
        self.invoke(self.b, "--agent", "all", "--check")
        self.invoke(self.b, "--update")
        self.assertIn(b"Next version", user.read_bytes())
        self.assertFalse((self.b / ".gemini/config" / extra).exists())
        self.remote.rename(self.remote.with_suffix(".offline"))
        self.invoke(self.b, "--background", installed=True)
        self.assertIn(b"Next version", user.read_bytes())
        self.assertIn("git fetch failed", self.invoke(self.b, "--status"))
        launched = self.invoke(self.b, "--launch", expected=1, inject="startup.open_app = lambda: print('desktop opened')")
        self.assertIn("desktop opened", launched)
        self.invoke(self.b, "--disable-auto-sync",
                    inject=None if sys.platform == "darwin" else "startup.platform_setup = lambda *a, **kw: None")
        self.assertNotIn("--background", (self.b / ".codex/hooks.json").read_text())
