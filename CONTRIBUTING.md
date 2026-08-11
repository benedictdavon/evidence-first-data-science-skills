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

1. Run `python3 validate_bundle.py`.
2. Run `npx skills add . --list` and confirm that all three skills are discovered.
3. Add or update eval cases when expected behavior changes.
4. Update `CHANGELOG.md` for user-visible changes.
