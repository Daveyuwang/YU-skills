import re
import shutil
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit


class StandaloneInstallTests(unittest.TestCase):
    def test_oss_ideas_guides_resolve_with_only_one_skill_installed(self):
        source = Path(__file__).resolve().parents[1] / "skills" / "oss-ideas"
        with tempfile.TemporaryDirectory() as tmp:
            installed = Path(tmp) / "skills" / source.name
            shutil.copytree(source, installed)
            for guide in installed.rglob("*.md"):
                content = guide.read_text(encoding="utf-8")
                for link in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", content):
                    target = urlsplit(link)
                    if target.scheme or target.netloc or not target.path:
                        continue
                    with self.subTest(guide=guide.name, link=link):
                        self.assertTrue((guide.parent / unquote(target.path)).exists())
