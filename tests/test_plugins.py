import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "plugins/mega-pack-studio/skills/goal-router/scripts/plugins.py"


class Plugins(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.project = self.root / "project"
        self.project.mkdir()
        self.local = self.project / ".mega-pack"
        self.src = self.root / "sample"
        self.manifest = self.src / ".codex-plugin/plugin.json"
        self.manifest.parent.mkdir(parents=True)
        self.manifest.write_text(json.dumps(dict(name="my-csv", version="1.0.0",
            description="Export CSV", skills="./skills/")))
        self.skill = self.src / "skills/export-csv/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.skill.write_text("---\nname: export-csv\ndescription: Export a table to CSV.\n---\nExport CSV.\n")

    def cli(self, *args, success=True):
        result = subprocess.run([sys.executable, SCRIPT, *args], cwd=self.project,
                                capture_output=True, text=True)
        if success:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_existing(self):
        self.cli("link", "my-csv", "--when", "Экспорт CSV", "--exclude", "Чтение")
        rule = json.loads(self.cli("list"))["my-csv"]
        self.assertEqual(rule["when"], "Экспорт CSV")
        self.assertEqual(rule["exclude"], "Чтение")
        self.cli("link", "my-csv", "--when", "Export tables")
        self.assertEqual(len(json.loads(self.cli("list"))), 1)
        self.cli("unlink", "my-csv")
        self.assertEqual(json.loads(self.cli("list")), {})

    def test_folder(self):
        self.cli("add", self.src, "--when", "Create CSV")
        f = self.local / ".agents/plugins/marketplace.json"
        data = json.loads(f.read_text())
        self.assertEqual(data["plugins"][0]["name"], "my-csv")
        self.assertTrue((self.local/data["plugins"][0]["source"]["path"]/"skills/export-csv/SKILL.md").is_file())
        self.cli("add", self.src, "--when", "duplicate", success=False)
        self.assertEqual(json.loads(self.cli("list"))["my-csv"]["when"], "Create CSV")

    def test_zip(self):
        archive = self.root / "demo.zip"
        with zipfile.ZipFile(archive, "w") as out:
            for path in (self.skill, self.manifest):
                out.write(path, "example-main/" + path.relative_to(self.src).as_posix())
        self.cli("add", archive, "--when", "CSV")
        self.assertIn("my-csv", json.loads(self.cli("list")))

    def test_invalid_archive(self):
        archive = self.root / "bad.zip"
        with zipfile.ZipFile(archive, "w") as out:
            out.write(self.manifest, ".codex-plugin/plugin.json")
            out.writestr("../escaped", "invalid")
        self.cli("add", archive, "--when", "CSV", success=False)
        self.assertFalse((self.local/"routes.json").exists())
        self.assertFalse((self.project/"escaped").exists())

    def test_invalid_plugin(self):
        for name in ("../bad", "mega-pack-studio", "bad@name"):
            self.cli("link", name, "--when", "CSV", success=False)
        self.manifest.write_text('{"name":"bad","skills":"../outside"}')
        self.cli("add", self.src, "--when", "test", success=False)

    def test_symlink(self):
        try:
            (self.src/"linked").symlink_to(self.manifest)
        except OSError:
            self.skipTest("Symlinks not available")
        self.cli("add", self.src, "--when", "CSV", success=False)
        self.assertFalse((self.local/"plugins/my-csv").exists())

    def test_multiple_plugins_and_unlink(self):
        self.cli("add", self.src, "--when", "one")
        data = json.loads(self.manifest.read_text())
        data["name"] = "another"
        self.manifest.write_text(json.dumps(data))
        self.cli("add", self.src, "--when", "two")
        self.cli("unlink", "my-csv")
        self.assertEqual(list(json.loads(self.cli("list"))), ["another"])
        catalog = json.loads((self.local/".agents/plugins/marketplace.json").read_text())
        self.assertEqual({x["name"] for x in catalog["plugins"]}, {"my-csv", "another"})

    def test_malformed_rule_store_preserved(self):
        self.local.mkdir()
        rules = self.local/"routes.json"
        rules.write_text("invalid")
        self.cli("link", "my-csv", "--when", "Export", success=False)
        self.assertEqual(rules.read_text(), "invalid")

    def test_check_does_not_import(self):
        self.assertIn("OK", self.cli("check", self.src))
        self.assertIn("OK", self.cli("check", self.skill))
        self.assertFalse(self.local.exists())

    def test_invalid_skill_blocks_add_and_install(self):
        self.cli("add", self.src, "--when", "CSV")
        bad = "---\nname: export-csv\n---\nNo description"
        self.skill.write_text(bad)
        self.cli("check", self.src, success=False)
        (self.local/"plugins/my-csv/skills/export-csv/SKILL.md").write_text(bad)
        self.cli("check", success=False)
        self.cli("install", "my-csv", success=False)

    def test_duplicate_skill_blocks_import(self):
        second = self.src/"skills/another/SKILL.md"
        second.parent.mkdir()
        second.write_bytes(self.skill.read_bytes())
        self.cli("add", self.src, "--when", "CSV", success=False)
        self.assertFalse(self.local.joinpath("routes.json").exists())

    def test_conflicting_mcp_servers(self):
        f = self.src/".mcp.json"
        f.write_text(json.dumps({"mcpServers":{"data":{"command":"node","args":["server.js"]}}}))
        self.cli("add", self.src, "--when", "CSV")
        data = json.loads(self.manifest.read_text())
        data["name"] = "other"
        self.manifest.write_text(json.dumps(data))
        self.cli("add", self.src, "--when", "another", success=False)
        self.assertFalse((self.local/"plugins/other").exists())
        f.unlink()
        self.assertIn("WARNING", self.cli("check", self.src))

    def test_zip_check_and_hook_overlap(self):
        hooks = self.src/"hooks.json"
        hooks.write_text(json.dumps({"hooks":{"Stop":[{"hooks":[{"type":"command","command":"echo ok"}]}]}}))
        self.cli("add", self.src, "--when", "CSV")
        archive = self.root/"new.zip"
        with zipfile.ZipFile(archive, "w") as out:
            out.writestr(".codex-plugin/plugin.json", '{"name":"extra","hooks":"./hooks.json"}')
            out.write(hooks,"hooks.json")
        self.assertIn("Stop", self.cli("check", archive))
