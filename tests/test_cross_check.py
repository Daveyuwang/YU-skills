import contextlib
import io
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / "skills" / "cross-check" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import cross_check


class CrossCheckTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.run_dir = self.root / "run"
        self.run_dir.mkdir()
        (self.run_dir / "brief.md").write_text("Review the example.", encoding="utf-8")
        self.resources = contextlib.ExitStack()
        self.addCleanup(self.resources.close)
        self.resources.enter_context(patch.object(cross_check, "USER_FILE", self.root / "defaults.json"))
        self.resources.enter_context(patch.dict(os.environ, {"CODEX_HOME": str(self.root), cross_check.PEER_ENV: ""}))

    def send(self, peer, *options):
        argv = ["cross_check", "send", "--to", peer, "--run-dir", str(self.run_dir), *options]
        with (
            patch.object(sys, "argv", argv),
            contextlib.redirect_stdout(io.StringIO()),
            contextlib.redirect_stderr(io.StringIO()),
        ):
            try:
                cross_check.main()
            except SystemExit as exc:
                return exc.code
        return 0

    def test_ambiguous_usage_warns_and_preserves_reply(self):
        model = "test-model"
        cases = [
            ({model: 0, "other": 8}, None, 2),
            ({"other": 8, model: 3}, None, 2),
            ({}, None, 2),
            ({model: 0}, None, 2),
            ({"other": 8}, "other", 2),
            ({model: 8}, model, 0),
            ({model + "-20261101": 8}, model + "-20261101", 0),
        ]
        for index, (usage, served, status) in enumerate(cases, 1):
            with self.subTest(usage=usage):
                result = {"result": "reply", "session_id": "example",
                          "modelUsage": {k: {"outputTokens": v} for k, v in usage.items()}}
                with patch.object(cross_check.shutil, "which", return_value="claude"), patch.object(
                    cross_check, "call", return_value=(0, json.dumps(result), "")
                ):
                    code = self.send("claude", "--model", model, "--prompt-file", str(self.run_dir / "brief.md"))
                self.assertEqual(code, status)
                prefix = f"round-{index:02d}"
                meta = cross_check.read_json(self.run_dir / (prefix + ".meta.json"))
                self.assertEqual(meta["served_model"], served)
                self.assertEqual((self.run_dir / (prefix + ".reply.md")).read_text(), "reply")

    def test_invalid_cwd_and_failed_launch_leave_retryable_state(self):
        project = self.root / "project"
        self.resources.enter_context(patch.dict(os.environ, {"CODEX_BIN": str(self.root / "missing-executable")}))
        self.assertEqual(self.send("codex", "--cwd", str(project)), 1)
        self.assertEqual([p.name for p in self.run_dir.iterdir()], ["brief.md"])
        project.mkdir()
        self.assertEqual(self.send("codex", "--cwd", str(project)), 1)
        self.assertFalse(cross_check.read_json(self.run_dir / "round-01.meta.json")["ok"])
        self.assertIn("Could not start", (self.run_dir / "round-01.log").read_text(encoding="utf-8"))
        self.assertFalse((self.run_dir / "session.json").exists())
        self.assertFalse((self.run_dir / ".send.lock").exists())
