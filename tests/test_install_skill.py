import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

from scripts import install_skill
from scripts.package import ROOT, RUNTIME_FILES


class InstallSkillTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)

    def test_install_both_hosts_copies_exact_allowlisted_files_without_leaking_paths(self):
        codex_dir = self.base / "codex-skills"
        agy_dir = self.base / "agy-skills"
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = install_skill.main(
                [
                    "--target",
                    "both",
                    "--codex-skills-dir",
                    str(codex_dir),
                    "--antigravity-skills-dir",
                    str(agy_dir),
                ]
            )
        self.assertEqual(rc, 0)
        payload = json.loads(out.getvalue())
        self.assertEqual(set(payload["installed_hosts"].keys()), {"codex", "antigravity"})
        self.assertNotIn(str(self.base), out.getvalue())

        for target_root in (codex_dir / "codex-antigravity-dialogue", agy_dir / "codex-antigravity-dialogue"):
            installed_rel = {
                p.relative_to(target_root).as_posix()
                for p in target_root.rglob("*")
                if p.is_file()
            }
            self.assertEqual(installed_rel, set(RUNTIME_FILES))
            for rel in RUNTIME_FILES:
                self.assertEqual((target_root / rel).read_bytes(), (ROOT / rel).read_bytes())

    def test_dry_run_writes_nothing(self):
        codex_dir = self.base / "codex-dry"
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            rc = install_skill.main(["--target", "codex", "--codex-skills-dir", str(codex_dir), "--dry-run"])
        self.assertEqual(rc, 0)
        self.assertFalse(codex_dir.exists())

    def test_default_codex_dir_respects_codex_home_env(self):
        custom = self.base / "custom-codex-home"
        resolved = install_skill.default_codex_skills_dir(env={"CODEX_HOME": str(custom)}, home=self.base)
        self.assertEqual(resolved, custom / "skills")

    def test_bridge_precheck_never_modifies_config_or_prints_secrets(self):
        fake_home = self.base / "home"
        codex_cfg = fake_home / ".codex" / "config.toml"
        codex_cfg.parent.mkdir(parents=True)
        raw_toml = '[mcp_servers.antigravity-bridge]\ncommand = "absent-node-bin"\n# secret-token-xyz\n'
        codex_cfg.write_text(raw_toml, encoding="utf-8")

        res = install_skill.check_host_bridge("codex", env={}, home=fake_home)
        self.assertTrue(res["config_found"])
        self.assertEqual(res["overall"], "blocked")
        self.assertFalse(res["live_probe_performed"])
        self.assertNotIn("secret-token-xyz", json.dumps(res))
        self.assertEqual(codex_cfg.read_text(encoding="utf-8"), raw_toml)

    def test_bridge_precheck_distinguishes_inspected_node_entry_from_incomplete_cli_shim(self):
        fake_home = self.base / "home-depth"
        agy_cfg = fake_home / ".gemini" / "antigravity" / "mcp_config.json"
        agy_cfg.parent.mkdir(parents=True)
        node_bin = self.base / "node.exe"
        node_bin.touch()
        entry_mjs = self.base / "antigravity-outbound-bridge.mjs"
        entry_mjs.touch()

        agy_cfg.write_text(
            json.dumps({"mcpServers": {"agent-bridge": {"command": str(node_bin), "args": [str(entry_mjs)]}}}),
            encoding="utf-8",
        )
        inspected = install_skill.check_host_bridge("antigravity", env={}, home=fake_home)
        self.assertEqual(inspected["overall"], "inspected")
        self.assertFalse(inspected["live_probe_performed"])

        cli_shim = self.base / "agent-bridge-cli.cmd"
        cli_shim.touch()
        agy_cfg.write_text(
            json.dumps({"mcpServers": {"agent-bridge": {"command": str(cli_shim), "args": []}}}),
            encoding="utf-8",
        )
        incomplete = install_skill.check_host_bridge("antigravity", env={}, home=fake_home)
        self.assertEqual(incomplete["overall"], "incomplete")
        self.assertEqual(incomplete["checks"][-1]["code"], "ENTRY_NOT_CHECKED")


if __name__ == "__main__":
    unittest.main()
