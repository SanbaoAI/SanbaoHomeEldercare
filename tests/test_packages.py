import hashlib
import json
from pathlib import Path, PurePosixPath
import posixpath
import re
import sys
import tempfile
import unittest
from zipfile import ZipFile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import build_packages


class PackageTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.output = Path(temp.name)
        self.checksums = build_packages.build(self.output)

    def test_doubao_and_workbuddy_skill_import_is_self_contained(self):
        with ZipFile(self.output / "sanbao-china-home-eldercare.zip") as package:
            files = set(package.namelist())
            self.assertEqual({name for name in files if name.endswith("SKILL.md")}, {"SKILL.md"})
            self.assertTrue({"LICENSE", "NOTICE.md"}.issubset(files))
            self.assertIn("\nname: sanbao-china-home-eldercare\n", package.read("SKILL.md").decode())
            for name in files - {"NOTICE.md", "LICENSE"}:
                for target in re.findall(r"\]\(([^)]+)\)", package.read(name).decode()):
                    if "://" not in target:
                        relative = posixpath.normpath(str(PurePosixPath(name).parent / target))
                        self.assertIn(relative, files, f"{name} -> {target}")

    def test_workbuddy_plugin_uses_the_same_skill_and_platform_model(self):
        with (
            ZipFile(self.output / "SanbaoHomeEldercare-WorkBuddy.zip") as plugin,
            ZipFile(self.output / "sanbao-china-home-eldercare.zip") as skill,
        ):
            manifest = json.loads(plugin.read(".codebuddy-plugin/plugin.json"))
            self.assertEqual(manifest["name"], "sanbao-home-eldercare")
            agent = plugin.read("agents/sanbao-china-home-eldercare.md").decode()
            self.assertIn("\nmodel: inherit\n", agent)
            self.assertIn(f"\nskills: {manifest['name']}:sanbao-china-home-eldercare\n", agent)
            for name in skill.namelist():
                path = name if name in {"LICENSE", "NOTICE.md"} else f"{build_packages.SKILL}/{name}"
                self.assertEqual(plugin.read(path), skill.read(name))
            market = json.loads((build_packages.ROOT / ".codebuddy-plugin/marketplace.json").read_text())
            self.assertEqual(market["plugins"][0]["name"], manifest["name"])
            self.assertEqual((build_packages.ROOT / market["plugins"][0]["source"]).resolve(), build_packages.ROOT)

    def test_packages_are_deterministic_and_limit_runtime_contents(self):
        self.assertEqual(build_packages.build(self.output), self.checksums)
        prohibited = re.compile(rb"api\.anthropic\.com|anthropic_api_key|\bmodel:\s*claude|\.claude/", re.I)
        for name, digest in self.checksums.items():
            path = self.output / name
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), digest)
            with ZipFile(path) as package:
                self.assertIsNone(package.testzip())
                for member in package.namelist():
                    self.assertFalse(PurePosixPath(member).is_absolute())
                    self.assertNotIn("..", PurePosixPath(member).parts)
                    self.assertNotRegex(member, r"(?:^|/)(?:\.git|\.env|mcp\.json)(?:/|$)")
                    self.assertNotRegex(package.read(member), prohibited)


if __name__ == "__main__":
    unittest.main()
