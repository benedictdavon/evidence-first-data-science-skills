# Contributing

## Scope

Changes should improve methodological correctness, visual clarity, portability, or evaluation coverage.

In scope:

- trigger and routing corrections;
- leakage and evaluation safeguards;
- chart-selection and visual-QA guidance;
- accessibility and statistical-integrity fixes;
- realistic eval cases;
- fixes to validation, `skills` CLI compatibility, or `vizkit`.

Out of scope:

- general data-science tutorials;
- duplicated material already covered by a reference;
- vendor-specific requirements in portable `SKILL.md` frontmatter;
- confidential data, project identifiers, or private examples;
- chart conventions that weaken or obscure the evidence.

## Pull requests

Before opening a pull request:

1. Install the validation dependency with `python3 -m pip install pyyaml`, then run `python3 validate_bundle.py`.
2. Run `npx skills add . --list` and confirm that all three skills are discovered.
3. Add or update positive, boundary, and negative eval cases when trigger or output behavior changes.
4. Map consequential methodological or visualization rules to evidence in `RESEARCH_FOUNDATIONS.md`; state conditions and label repository policy explicitly.
5. Keep references directly linked from `SKILL.md` and update every affected link when moving a file.
6. Update `CHANGELOG.md` for user-visible changes.
