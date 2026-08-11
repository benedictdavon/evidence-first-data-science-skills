"""Validate the bundle against portable Agent Skills constraints."""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
SKILLS_ROOT = ROOT / "skills"
SKILLS = (
    "data-science-workflow",
    "analytical-data-visualization",
    "explanatory-data-visualization",
)

NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def fail(msg: str) -> None:
    raise AssertionError(msg)


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        fail("Missing YAML frontmatter start")
    parts = text.split("---", 2)
    if len(parts) < 3:
        fail("Malformed YAML frontmatter")
    fm_text = parts[1]
    body = parts[2].lstrip("\n")

    # Canonical bundle intentionally uses simple scalar fields only.
    fm: dict[str, str] = {}
    for line in fm_text.splitlines():
        line = line.strip()
        if not line:
            continue
        if ":" not in line:
            fail(f"Unsupported/malformed frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        fm[key.strip()] = value.strip()
    return fm, body


def validate_skill(name: str) -> None:
    skill_dir = SKILLS_ROOT / name
    entry = skill_dir / "SKILL.md"
    if not entry.exists():
        fail(f"Missing {entry}")

    text = entry.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(text)

    if set(fm) != {"name", "description"}:
        fail(
            f"{entry}: canonical portable frontmatter should contain only "
            f"name and description; got {sorted(fm)}"
        )

    if fm["name"] != name:
        fail(f"{entry}: name must match parent directory")
    if not NAME_RE.fullmatch(name):
        fail(f"{entry}: invalid Agent Skills name")
    if not (1 <= len(name) <= 64):
        fail(f"{entry}: name length outside 1..64")
    if not (1 <= len(fm["description"]) <= 1024):
        fail(f"{entry}: description length outside 1..1024")
    if not fm["description"].lower().startswith("use this skill"):
        fail(f"{entry}: description should front-load trigger guidance")

    # Progressive disclosure guardrail.
    line_count = len(text.splitlines())
    if line_count > 500:
        fail(f"{entry}: {line_count} lines; keep SKILL.md under 500 lines")

    # Validate relative markdown links to bundled support files.
    for match in re.finditer(r"\]\(((?:references|examples|evals)/[^)]+)\)", body):
        rel = Path(match.group(1))
        if not (skill_dir / rel).exists():
            fail(f"{entry}: broken supporting-file link: {rel}")

    eval_path = skill_dir / "evals" / "evals.json"
    if not eval_path.exists():
        fail(f"{skill_dir}: missing evals/evals.json")
    payload = json.loads(eval_path.read_text(encoding="utf-8"))
    if payload.get("skill_name") != name:
        fail(f"{eval_path}: skill_name mismatch")
    if not isinstance(payload.get("evals"), list) or len(payload["evals"]) < 3:
        fail(f"{eval_path}: expected at least 3 eval cases")

    # Ensure each eval has minimum portable fields.
    for case in payload["evals"]:
        if not case.get("id") or not case.get("prompt") or not case.get("expected_output"):
            fail(f"{eval_path}: malformed eval case: {case}")

    openai_yaml = skill_dir / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        fail(f"{skill_dir}: missing agents/openai.yaml")
    openai_text = openai_yaml.read_text(encoding="utf-8")
    for required in ("display_name:", "short_description:", "default_prompt:"):
        if required not in openai_text:
            fail(f"{openai_yaml}: missing {required}")
    if f"${name}" not in openai_text:
        fail(f"{openai_yaml}: default_prompt must mention ${name}")


def validate_vizkit() -> None:
    sys.path.insert(0, str(ROOT))
    try:
        with tempfile.TemporaryDirectory() as mpl_config:
            previous_config = os.environ.get("MPLCONFIGDIR")
            os.environ["MPLCONFIGDIR"] = mpl_config
            try:
                from vizkit import available_modes, style_context
                assert {"analytical", "paper", "presentation"}.issubset(
                    set(available_modes())
                )
                try:
                    import matplotlib.pyplot as plt
                except Exception:
                    print("SKIP: Matplotlib not installed; style runtime validation skipped")
                    return

                for mode in ("analytical", "paper", "presentation"):
                    with style_context(mode):
                        fig, ax = plt.subplots(figsize=(4, 2.5))
                        ax.plot([0, 1, 2], [1, 2, 1])
                        ax.set_title(f"{mode} validation")
                        plt.close(fig)
            finally:
                if previous_config is None:
                    os.environ.pop("MPLCONFIGDIR", None)
                else:
                    os.environ["MPLCONFIGDIR"] = previous_config
    finally:
        sys.path.pop(0)


def validate_installer() -> None:
    script = ROOT / "install_skills.py"
    with tempfile.TemporaryDirectory() as td:
        # Test each project host mapping without modifying user home.
        for host in ("agents", "codex", "copilot", "claude", "all"):
            target = Path(td) / host
            target.mkdir()
            proc = subprocess.run(
                [
                    sys.executable,
                    str(script),
                    "--scope", "project",
                    "--host", host,
                    "--target", str(target),
                ],
                cwd=ROOT,
                capture_output=True,
                text=True,
            )
            if proc.returncode != 0:
                fail(f"Installer failed for host={host}: {proc.stderr}")

            expected_roots = [target / ".agents" / "skills"]
            if host == "claude":
                expected_roots = [target / ".claude" / "skills"]
            elif host == "all":
                expected_roots.append(target / ".claude" / "skills")

            for dest_root in expected_roots:
                for skill_name in SKILLS:
                    if not (dest_root / skill_name / "SKILL.md").exists():
                        fail(
                            f"Installer did not create {dest_root / skill_name / 'SKILL.md'}"
                        )


def validate_repository_hygiene() -> None:
    forbidden = [
        path.relative_to(ROOT)
        for path in ROOT.rglob("*")
        if path.name == "__pycache__" or path.suffix == ".pyc"
    ]
    if forbidden:
        fail(f"Compiled/cache files must not be published: {forbidden}")


def main() -> int:
    for name in SKILLS:
        validate_skill(name)
        print(f"OK skill: {name}")
    validate_vizkit()
    print("OK: vizkit")
    validate_installer()
    print("OK: installer")
    validate_repository_hygiene()
    print("OK: repository hygiene")
    print("Portable Agent Skills bundle validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
