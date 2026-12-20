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
                    if target.scheme or target.netloc:
                        continue
                    with self.subTest(skill=skill, guide=guide.name, link=link):
                        file = guide.parent / unquote(target.path) if target.path else guide
                        self.assertTrue(file.is_file())
                        if target.fragment and file.suffix == ".md":
                            headings = re.findall(r"^#{1,6}\s+(.+)$", file.read_text(encoding="utf-8"), re.M)
                            anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                            self.assertIn(unquote(target.fragment), anchors)

    def test_all_skills_install_independently(self):
        root = Path(__file__).resolve().parents[1] / "skills"
        skills = sorted(path for path in root.iterdir() if path.is_dir())
        self.assertTrue(skills)
        for skill in skills:
            with self.subTest(skill=skill.name):
                self.assertTrue((skill / "SKILL.md").is_file())
                self.check_standalone_guides(skill.name)
