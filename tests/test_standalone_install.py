import re
import shutil
import tempfile
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit


class StandaloneInstallTests(unittest.TestCase):
    def check_standalone_guides(self, skill):
        source = Path(__file__).resolve().parents[1] / "skills" / skill
        with tempfile.TemporaryDirectory() as tmp:
            installed = Path(tmp) / "skills" / source.name
            shutil.copytree(source, installed)
            for guide in installed.rglob("*.md"):
                content = guide.read_text(encoding="utf-8")
                for link in re.findall(r"\[[^\]\n]*\]\(([^)\s]+)\)", content):
                    target = urlsplit(link)
                    if target.scheme or target.netloc or not target.path:
                        continue
                    with self.subTest(skill=skill, guide=guide.name, link=link):
                        self.assertTrue((guide.parent / unquote(target.path)).exists())

    def test_oss_ideas_guides_resolve_with_only_one_skill_installed(self):
        self.check_standalone_guides("oss-ideas")

    def test_research_loop_guides_resolve_with_only_one_skill_installed(self):
        self.check_standalone_guides("research-loop")

    def test_research_literature_guides_resolve_with_only_one_skill_installed(self):
        self.check_standalone_guides("research-literature")

    def test_zoom_out_guides_resolve_with_only_one_skill_installed(self):
        self.check_standalone_guides("zoom-out")
