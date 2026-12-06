"""Cross-platform installer for the codex-antigravity-dialogue skill (Python 3.11+ stdlib).

Copies only the allowlisted skill files into OpenAI Codex and/or Google Antigravity
skill directories, without modifying any MCP server configuration or credentials.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts import doctor
from scripts.package import ROOT, RUNTIME_FILES, VERSION

SKILL_NAME = "codex-antigravity-dialogue"


def default_codex_skills_dir(env: dict[str, str] | None = None, home: Path | None = None) -> Path:
    env_map = os.environ if env is None else env
    base_home = Path.home() if home is None else home
    codex_home = env_map.get("CODEX_HOME", "").strip()
    if codex_home:
        return Path(codex_home).expanduser() / "skills"
    return base_home / ".codex" / "skills"


def default_antigravity_skills_dir(home: Path | None = None) -> Path:
    base_home = Path.home() if home is None else home
    return base_home / ".gemini" / "config" / "skills"


def default_bridge_config_candidates(
    host: str,
    env: dict[str, str] | None = None,
    home: Path | None = None,
) -> list[Path]:
    env_map = os.environ if env is None else env
    base_home = Path.home() if home is None else home
    if host == "codex":
        codex_home = env_map.get("CODEX_HOME", "").strip()
        root = Path(codex_home).expanduser() if codex_home else (base_home / ".codex")
        return [root / "config.toml"]
    return [
        base_home / ".gemini" / "antigravity" / "mcp_config.json",
        base_home / ".gemini" / "config" / "mcp_config.json",
    ]


def install_to_dir(dest_skills_dir: Path, dry_run: bool = False) -> dict[str, object]:
    skill_dir = dest_skills_dir / SKILL_NAME
    if not dry_run:
        skill_dir.mkdir(parents=True, exist_ok=True)
        for relative in RUNTIME_FILES:
            src = ROOT / relative
            dst = skill_dir / relative
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    return {
        "skill": SKILL_NAME,
        "version": VERSION,
        "dry_run": dry_run,
        "file_count": len(RUNTIME_FILES),
        "files": list(RUNTIME_FILES),
    }


def check_host_bridge(
    host: str,
    env: dict[str, str] | None = None,
    home: Path | None = None,
) -> dict[str, object]:
    for candidate in default_bridge_config_candidates(host, env=env, home=home):
        if candidate.is_file():
            try:
                checks = doctor.inspect_config(candidate, host)
                states = {item["state"] for item in checks}
                overall = "blocked" if "fail" in states else ("inspected" if states == {"pass"} else "incomplete")
                return {
                    "host": host,
                    "config_found": True,
                    "overall": overall,
                    "live_probe_performed": False,
                    "checks": checks,
                }
            except ValueError:
                return {"host": host, "config_found": True, "overall": "invalid_config", "checks": []}
    return {"host": host, "config_found": False, "overall": "config_not_found", "checks": []}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Install codex-antigravity-dialogue into Codex and/or Antigravity skill directories."
    )
    parser.add_argument(
        "--target",
        choices=("both", "codex", "antigravity"),
        default="both",
        help="Which host skill directory to install into (default: both).",
    )
    parser.add_argument("--codex-skills-dir", help="Override target Codex skills parent directory.")
    parser.add_argument("--antigravity-skills-dir", help="Override target Antigravity skills parent directory.")
    parser.add_argument("--dry-run", action="store_true", help="Preview installation without writing files.")
    parser.add_argument(
        "--check-bridge",
        action="store_true",
        help="Run read-only redacted MCP config check after installing.",
    )
    args = parser.parse_args(argv)

    targets: list[tuple[str, Path]] = []
    if args.target in ("both", "codex"):
        c_dir = Path(args.codex_skills_dir).expanduser() if args.codex_skills_dir else default_codex_skills_dir()
        targets.append(("codex", c_dir))
    if args.target in ("both", "antigravity"):
        a_dir = (
            Path(args.antigravity_skills_dir).expanduser()
            if args.antigravity_skills_dir
            else default_antigravity_skills_dir()
        )
        targets.append(("antigravity", a_dir))

    installed = {}
    for host, parent_dir in targets:
        installed[host] = install_to_dir(parent_dir, dry_run=args.dry_run)

    report: dict[str, object] = {
        "skill": SKILL_NAME,
        "version": VERSION,
        "dry_run": args.dry_run,
        "installed_hosts": installed,
    }
    if args.check_bridge:
        report["bridge_precheck"] = {host: check_host_bridge(host) for host, _ in targets}

    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
