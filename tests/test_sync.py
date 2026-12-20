import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import sync


class ProfileTests(unittest.TestCase):
    def test_native_antigravity_install_check_and_retire(self):
        self.assertEqual(sync.agents("both"), ["codex", "claude"])
        self.assertEqual(sync.agents("all"), ["codex", "claude", "antigravity"])
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            src = home / "source"
            shutil.copytree(sync.ROOT / "skills", src / "skills")
            app = home / ".gemini/config"
            env = dict(os.environ, HOME=str(home), USERPROFILE=str(home))

            def run(*args, expected=0):
                result = subprocess.run([sys.executable, "-B", sync.ROOT / "sync.py",
                                         "--agent", "antigravity", *args],
                                        env=env, cwd=home, capture_output=True)
                self.assertEqual(result.returncode, expected, result.stderr)

            run("--check", expected=1)
            self.assertFalse(app.exists())
            notes = app / "skills/research-loop/my-notes.md"
            notes.parent.mkdir(parents=True)
            notes.write_bytes(b"Private notes")
            (app / "AGENTS.md").write_bytes(b"Local rules\n")
            run()
            run("--check")
            self.assertTrue((app / "AGENTS.md").read_bytes().startswith(b"Local rules\n"))
            self.assertTrue((app / "skills/anti-defensive-writing/SKILL.md").is_file())
            script = Path("skills/research-writing/scripts/submission_pdf.py")
            self.assertEqual((app / script).read_bytes(), (src / script).read_bytes())
            stamp = (app / script).stat().st_mtime_ns
            run()
            self.assertEqual((app / script).stat().st_mtime_ns, stamp)
            (app / script).write_bytes(b"Local version")
            run("--check", expected=1)
            (src / script).unlink()
            with patch.object(Path, "home", return_value=home), patch.object(sync, "ROOT", src):
                with self.assertRaisesRegex(ValueError, "edited retired"):
                    list(sync.target_files("antigravity"))
            self.assertEqual((app / script).read_bytes(), b"Local version")
            self.assertEqual(notes.read_bytes(), b"Private notes")

    def test_native_manifest_cannot_escape_skills(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp).resolve()
            record = home / ".yu-skills/antigravity.json"
            record.parent.mkdir()
            record.write_text(json.dumps({"../local.md": "untrusted"}))
            with patch.object(Path, "home", return_value=home):
                with self.assertRaisesRegex(ValueError, "Unexpected Antigravity path"):
                    list(sync.target_files("antigravity"))

    def test_keep_local_notes_and_upgrade_legacy_defaults(self):
        local = "## Local workspace\r\n\r\n设备设置\r\n\r\n"
        tail = "\r\n\r\nAdditional local preference.\r\n## Other\r\nKeep this.\r\n"
        old = local + sync.HEADING + "\r\nOld defaults apply to those calls." + tail
        new = sync.merge(old, sync.DEFAULTS.read_text(encoding="utf-8"))
        self.assertTrue(new.startswith(local))
        self.assertTrue(new.endswith(tail))
        self.assertNotIn("Old defaults", new)
        self.assertNotIn("\n", new.replace("\r\n", ""))
        self.assertEqual(sync.merge(new, sync.DEFAULTS.read_text(encoding="utf-8")), new)

    def test_replace_only_managed_section(self):
        block = sync.merge("Keep", sync.HEADING + "\nold")
        new = sync.merge(block + "\nNotes", sync.HEADING + "\nnew")
        self.assertEqual(new, "Keep\n\n" + sync.HEADING + "\nnew\n" + sync.END + "\n\nNotes")
        with self.assertRaises(ValueError):
            sync.merge(block + block, "ambiguous")

    def test_versions_and_personal_skill(self):
        versions = [json.loads((sync.ROOT / name / "plugin.json").read_text(encoding="utf-8"))["version"]
                    for name in (".claude-plugin", ".codex-plugin")]
        self.assertEqual(*versions)
        self.assertIn("name: anti-defensive-writing", (sync.PERSONAL / "anti-defensive-writing/SKILL.md")
                      .read_text(encoding="utf-8"))


@unittest.skipUnless(os.getenv("YU_TEST_CLI") == "1", "set YU_TEST_CLI=1 to test both installed CLIs")
class InstalledClients(unittest.TestCase):
    def test_clean_install_check_repair_repeat(self):
        with tempfile.TemporaryDirectory(prefix="yu sync ") as tmp:
            home = Path(tmp)
            # CLI installers copy the whole marketplace. Test a distributable tree
            # without the host checkout's Git objects or untracked local files.
            source_root = home / "YU skills"
            for item in (".codex-plugin", ".claude-plugin", ".agents", "personal", "skills", "assets"):
                shutil.copytree(sync.ROOT / item, source_root / item)
            (source_root / "docs").mkdir()
            shutil.copy2(sync.DEFAULTS, source_root / "docs")
            shutil.copy2(sync.ROOT / "sync.py", source_root)
            codex = home / "codex test"
            claude = home / "claude test"
            env = dict(os.environ, HOME=tmp, USERPROFILE=tmp, CODEX_HOME=str(codex),
                       CLAUDE_CONFIG_DIR=str(claude), PYTHONUTF8="1")
            def run(*args, expected=0):
                proc = subprocess.run([sys.executable, "-B", str(source_root / "sync.py"), "--agent", "both", *args],
                                      cwd=tmp, env=env, capture_output=True, encoding="utf-8")
                self.assertEqual(proc.returncode, expected, proc.stdout + proc.stderr)

            run("--check", expected=1)
            self.assertFalse(codex.exists())
            run()
            regular = codex / "AGENTS.md"
            override = codex / "AGENTS.override.md"
            personal = home / ".agents/skills/anti-defensive-writing/SKILL.md"
            source = sync.PERSONAL / "anti-defensive-writing/SKILL.md"
            self.assertEqual(personal.read_bytes(), source.read_bytes())
            self.assertEqual((claude / "skills/anti-defensive-writing/SKILL.md").read_bytes(), source.read_bytes())
            self.assertIn(sync.HEADING, (claude / "CLAUDE.md").read_text(encoding="utf-8"))
            original = regular.read_bytes()
            self.assertIn(sync.DEFAULTS.read_text(encoding="utf-8").strip(), original.decode())
            override.write_bytes(b"\xef\xbb\xbf# Local\r\nkeep me\r\n")
            personal.write_text("local version", encoding="utf-8")
            run("--check", expected=1)
            self.assertEqual(personal.read_bytes(), b"local version")
            run()
            self.assertTrue(override.read_bytes().startswith(b"\xef\xbb\xbf# Local\r\nkeep me\r\n"))
            self.assertEqual(regular.read_bytes(), original)
            self.assertEqual(personal.read_bytes(), source.read_bytes())
            backups = list((home / ".yu-skills/backups").iterdir())
            self.assertIn(b"local version", [p.read_bytes() for p in backups])
            tracked = [regular, override, personal, claude / "CLAUDE.md"]
            before = [p.stat().st_mtime_ns for p in tracked]
            run()
            run("--check")
            self.assertEqual(before, [p.stat().st_mtime_ns for p in tracked])
            self.assertEqual(len(backups), len(list((home / ".yu-skills/backups").iterdir())))
