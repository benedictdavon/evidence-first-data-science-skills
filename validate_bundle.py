"""Validate the repository's portable Agent Skills package and support files.

This is a static/package validator. It does not execute the behavioral eval
prompts or establish that an agent's analysis is statistically valid.
"""

from __future__ import annotations

import importlib.util
import json
import os
import re
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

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


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    if not text.startswith("---\n"):
        fail("Missing YAML frontmatter start")
    parts = text.split("---", 2)
    if len(parts) < 3:
        fail("Malformed YAML frontmatter")
    fm_text = parts[1]
    body = parts[2].lstrip("\n")

    try:
        fm = yaml.safe_load(fm_text)
    except yaml.YAMLError as exc:
        fail(f"Malformed YAML frontmatter: {exc}")
    if not isinstance(fm, dict):
        fail("YAML frontmatter must be a mapping")
    return fm, body


def validate_markdown_links() -> None:
    link_re = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")

    for markdown_path in ROOT.rglob("*.md"):
        if ".git" in markdown_path.parts:
            continue
        text = markdown_path.read_text(encoding="utf-8")
        for raw_target in link_re.findall(text):
            target = raw_target.strip().strip("<>")
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue

            relative_path = Path(unquote(parsed.path))
            resolved = (markdown_path.parent / relative_path).resolve()
            try:
                resolved.relative_to(ROOT)
            except ValueError:
                fail(f"{markdown_path}: link escapes repository: {target}")
            if not resolved.exists():
                fail(f"{markdown_path}: broken repository-relative link: {target}")


def validate_yaml_files() -> None:
    for yaml_path in (*ROOT.rglob("*.yaml"), *ROOT.rglob("*.yml")):
        if ".git" in yaml_path.parts:
            continue
        try:
            yaml.safe_load(yaml_path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            fail(f"{yaml_path}: malformed YAML: {exc}")


def validate_skill(name: str) -> int:
    skill_dir = SKILLS_ROOT / name
    entry = skill_dir / "SKILL.md"
    if not entry.exists():
        fail(f"Missing {entry}")

    text = entry.read_text(encoding="utf-8")
    fm, _body = parse_frontmatter(text)

    if set(fm) != {"name", "description"}:
        fail(
            f"{entry}: canonical portable frontmatter should contain only "
            f"name and description; got {sorted(fm)}"
        )

    if not isinstance(fm["name"], str) or not isinstance(fm["description"], str):
        fail(f"{entry}: name and description must be strings")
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

    eval_path = skill_dir / "evals" / "evals.json"
    if not eval_path.exists():
        fail(f"{skill_dir}: missing evals/evals.json")
    payload = json.loads(eval_path.read_text(encoding="utf-8"))
    if payload.get("skill_name") != name:
        fail(f"{eval_path}: skill_name mismatch")
    cases = payload.get("evals")
    if not isinstance(cases, list) or len(cases) < 16:
        fail(f"{eval_path}: expected at least 16 eval cases")

    ids: set[str] = set()
    prompts: set[str] = set()
    trigger_values: set[bool] = set()
    required_case_fields = {
        "id",
        "should_trigger",
        "tags",
        "prompt",
        "expected_output",
    }
    for case in cases:
        if not isinstance(case, dict) or set(case) != required_case_fields:
            fail(f"{eval_path}: eval fields must be {sorted(required_case_fields)}")
        case_id = case["id"]
        if not isinstance(case_id, str) or not NAME_RE.fullmatch(case_id):
            fail(f"{eval_path}: invalid eval id: {case_id!r}")
        if case_id in ids:
            fail(f"{eval_path}: duplicate eval id: {case_id}")
        ids.add(case_id)

        should_trigger = case["should_trigger"]
        if not isinstance(should_trigger, bool):
            fail(f"{eval_path}: should_trigger must be boolean for {case_id}")
        trigger_values.add(should_trigger)

        tags = case["tags"]
        if (
            not isinstance(tags, list)
            or not tags
            or any(not isinstance(tag, str) or not NAME_RE.fullmatch(tag) for tag in tags)
            or len(tags) != len(set(tags))
        ):
            fail(f"{eval_path}: tags must be unique kebab-case strings for {case_id}")

        prompt = case["prompt"]
        expected = case["expected_output"]
        if not isinstance(prompt, str) or not prompt.strip():
            fail(f"{eval_path}: prompt must be non-empty for {case_id}")
        if prompt in prompts:
            fail(f"{eval_path}: duplicate prompt for {case_id}")
        prompts.add(prompt)
        if not isinstance(expected, str) or len(expected.strip()) < 20:
            fail(f"{eval_path}: expected_output is too short for {case_id}")

    if trigger_values != {True, False}:
        fail(f"{eval_path}: include both triggering and non-triggering cases")
    if sum(case["should_trigger"] is False for case in cases) < 3:
        fail(f"{eval_path}: include at least 3 realistic non-triggering cases")

    openai_yaml = skill_dir / "agents" / "openai.yaml"
    if not openai_yaml.exists():
        fail(f"{skill_dir}: missing agents/openai.yaml")
    try:
        openai_data = yaml.safe_load(openai_yaml.read_text(encoding="utf-8"))
    except yaml.YAMLError as exc:
        fail(f"{openai_yaml}: malformed YAML: {exc}")
    if not isinstance(openai_data, dict) or not isinstance(
        openai_data.get("interface"), dict
    ):
        fail(f"{openai_yaml}: expected an interface mapping")
    interface = openai_data["interface"]
    for required in ("display_name", "short_description", "default_prompt"):
        if not isinstance(interface.get(required), str) or not interface[required].strip():
            fail(f"{openai_yaml}: missing non-empty interface.{required}")
    if f"${name}" not in interface["default_prompt"]:
        fail(f"{openai_yaml}: default_prompt must mention ${name}")

    return len(cases)


def validate_vizkit() -> None:
    if importlib.util.find_spec("matplotlib") is None:
        print("SKIP: Matplotlib not installed; style runtime validation skipped")
        return

    sys.path.insert(0, str(ROOT))
    try:
        with tempfile.TemporaryDirectory() as mpl_config:
            previous_config = os.environ.get("MPLCONFIGDIR")
            os.environ["MPLCONFIGDIR"] = mpl_config
            try:
                import matplotlib.pyplot as plt
                from vizkit import available_modes, style_context

                assert {"analytical", "paper", "presentation"}.issubset(
                    set(available_modes())
                )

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


def validate_repository_hygiene() -> None:
    forbidden_names = {
        "__pycache__",
        ".pytest_cache",
        ".mypy_cache",
        ".ruff_cache",
        ".ipynb_checkpoints",
        ".DS_Store",
        "Thumbs.db",
    }
    forbidden = [
        path.relative_to(ROOT)
        for path in ROOT.rglob("*")
        if ".git" not in path.parts
        and (
            path.name in forbidden_names
            or path.suffix in {".pyc", ".pyo"}
            or path.name.endswith("~")
        )
    ]
    if forbidden:
        fail(f"Generated/cache files must not be published: {forbidden}")


def main() -> int:
    validate_yaml_files()
    print("OK: YAML")
    for name in SKILLS:
        eval_count = validate_skill(name)
        print(f"OK skill: {name}; eval fixtures: {eval_count} (static schema/coverage only)")
    validate_markdown_links()
    print("OK: Markdown links")
    validate_vizkit()
    print("OK: vizkit")
    validate_repository_hygiene()
    print("OK: repository hygiene")
    print("Portable Agent Skills bundle validation passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
