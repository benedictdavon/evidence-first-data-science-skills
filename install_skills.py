"""Install the canonical Agent Skills bundle for multiple agent hosts."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path

SKILL_NAMES = (
    "data-science-workflow",
    "analytical-data-visualization",
    "explanatory-data-visualization",
)

HOSTS = ("agents", "codex", "copilot", "claude", "all")


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Install evidence-first data-science Agent Skills."
    )
    p.add_argument("--scope", choices=("user", "project"), required=True)
    p.add_argument("--host", choices=HOSTS, required=True)
    p.add_argument(
        "--target",
        type=Path,
        default=Path.cwd(),
        help="Repository root for project scope. Ignored for user scope.",
    )
    p.add_argument(
        "--skills",
        nargs="*",
        choices=SKILL_NAMES,
        default=list(SKILL_NAMES),
        help="Install only selected skills.",
    )
    p.add_argument("--force", action="store_true")
    p.add_argument("--dry-run", action="store_true")
    return p.parse_args()


def destination_roots(scope: str, host: str, target: Path) -> list[Path]:
    if scope == "user":
        roots = {
            "agents": Path.home() / ".agents" / "skills",
            "codex": Path.home() / ".codex" / "skills",
            "copilot": Path.home() / ".copilot" / "skills",
            "claude": Path.home() / ".claude" / "skills",
        }
        if host == "all":
            return list(roots.values())
        return [roots[host]]

    target = target.resolve()
    roots = {
        "agents": target / ".agents" / "skills",
        "codex": target / ".agents" / "skills",
        "copilot": target / ".agents" / "skills",
        "claude": target / ".claude" / "skills",
    }
    if host == "all":
        # Codex, Copilot, and generic clients share the project location.
        return [roots["agents"], roots["claude"]]
    if host in roots:
        return [roots[host]]
    raise ValueError(host)


def main() -> int:
    args = parse_args()
    bundle_root = Path(__file__).resolve().parent
    source_root = bundle_root / "skills"

    destinations = destination_roots(args.scope, args.host, args.target)

    if args.scope == "project" and args.host == "all":
        print(
            "NOTE: project --host all creates both .agents/skills and "
            ".claude/skills. Current GitHub Copilot can discover project skills "
            "from both. For a multi-agent personal setup, user --host all is "
            "usually cleaner."
        )

    plan: list[tuple[Path, Path]] = []
    for name in args.skills:
        src = source_root / name
        if not src.exists():
            raise FileNotFoundError(f"Missing canonical skill: {src}")
        for dest_root in destinations:
            dst = dest_root / name
            if dst.exists() and not args.force:
                raise FileExistsError(
                    f"{dst} already exists. Use --force only when replacement is intended."
                )
            plan.append((src, dst))

    for src, dst in plan:
        action = "WOULD COPY" if args.dry_run else "COPY"
        print(f"{action} {src} -> {dst}")
        if args.dry_run:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
