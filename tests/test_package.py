import json
from pathlib import Path
import re
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT / "plugins/mega-pack-studio"
SKILL = PLUGIN / "skills/goal-router"


class Package(unittest.TestCase):
    def test_links_and_languages(self):
        for file in [ROOT/"README.md", *PLUGIN.rglob("*.md")]:
            for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding="utf-8")):
                if not link.startswith(("https://", "#")):
                    self.assertTrue((file.parent / link).exists(), link)
        for lang in ["ru", "en", "es", "zh-CN"]:
            guide = (SKILL/"guides"/(lang+".md")).read_text(encoding="utf-8")
            self.assertIn("RipIDX/multiply-plugin-codex", guide)
            for cmd in ["add", "install", "list", "link", "unlink"]:
                self.assertIn(f"plugins.py {cmd}", guide)

    def test_archive_matches_source(self):
        manifest = json.loads((PLUGIN/".codex-plugin/plugin.json").read_text())
        with ZipFile(ROOT/"dist"/f"mega-pack-studio-{manifest['version']}.zip") as archive:
            self.assertIsNone(archive.testzip())
            expected = {p.relative_to(PLUGIN).as_posix():p.read_bytes() for p in PLUGIN.rglob("*")
                        if p.is_file() and "__pycache__" not in p.parts}
            self.assertEqual({p:archive.read(p) for p in archive.namelist()}, expected)
            self.assertEqual(sum(p.endswith("/SKILL.md") for p in archive.namelist()), 1)
