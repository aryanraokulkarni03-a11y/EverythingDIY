from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class LayoutTest(unittest.TestCase):
    def test_project_install(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / ".claude/skills/everythingdiy"
            shutil.copytree(ROOT / "skill/everythingdiy", path)
            instructions = (path / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn("name: everythingdiy", instructions.split("---")[1])
            for rel in ("references/guidebook-quality.md", "scripts/check_updates.py"):
                self.assertIn(rel, instructions)
                self.assertTrue((path / rel).is_file())

    def test_example_links(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for name, magic in (("desk-sign.pdf", b"%PDF-"), ("preview.png", b"\x89PNG")):
            rel = "examples/desk-sign/" + name
            self.assertIn(rel, readme)
            self.assertTrue((ROOT / rel).read_bytes().startswith(magic))
