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
        for file in [ROOT/"README.md", *SKILL.rglob("*.md")]:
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
            names = set(archive.namelist())
            self.assertEqual([p for p in names if p.endswith("/plugin.json")], [".codex-plugin/plugin.json"])
            ids = [route for guide in (SKILL/"references").glob("*.md")
                   for route in re.findall(r"^- `([^ ]+?)` ", guide.read_text(encoding="utf-8"), re.M)]
            self.assertEqual(len(set(ids)), 88)
            entries = {f"skills/{key}/SKILL.md" for key in ids + ["goal-router"]}
            self.assertEqual({p for p in names if p.endswith("/SKILL.md")}, entries)
            for path in entries:
                self.assertIn(b"description:", archive.read(path))
            self.assertIn("skills/hyperframes/scripts/plugin-cli.mjs", names)
            self.assertIn("skills/impeccable/scripts/impeccable", names)

    def test_connections(self):
        items = json.loads((ROOT/".agents/plugins/marketplace.json").read_text())["plugins"]
        names = {i["name"] for i in items}
        self.assertEqual(names, {"mega-pack-studio","context7","remotion","figma","browser","dcc-mcp"})
        for item in items:
            folder = ROOT/item["source"]["path"]
            data = json.loads((folder/".codex-plugin/plugin.json").read_text())
            self.assertEqual(item["name"], data["name"])
            if item["name"] != "mega-pack-studio":
                self.assertTrue(json.loads((folder/data["mcpServers"]).read_text())["mcpServers"])
