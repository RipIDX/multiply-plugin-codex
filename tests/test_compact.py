import json
from pathlib import Path
import unittest
from zipfile import ZipFile


class ImportArchive(unittest.TestCase):
    def test_compact(self):
        path = Path(__file__).resolve().parents[1]/"dist/mega-pack-studio-3.0.0-compact.zip"
        self.assertLessEqual(path.stat().st_size, 100_000_000)
        with ZipFile(path) as archive:
            self.assertIsNone(archive.testzip())
            self.assertLessEqual(sum(f.file_size for f in archive.infolist()), 512_000_000)
            names = archive.namelist()
            self.assertEqual([n for n in names if n.endswith("/plugin.json")], [".codex-plugin/plugin.json"])
            self.assertEqual(sum(n.endswith("/SKILL.md") for n in names), 89)
            manifest = json.loads(archive.read(".codex-plugin/plugin.json"))
            for key, section in [("mcpServers","mcpServers"), ("hooks","hooks")]:
                self.assertEqual(len(json.loads(archive.read(manifest[key][2:]))[section]), 5)
