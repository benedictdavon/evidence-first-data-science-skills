# Validation scope

This repository contains package checks and qualitative evaluation fixtures. They answer different questions:

| Layer | What it checks | What it does not establish |
|---|---|---|
| Static bundle validation | YAML, skill frontmatter, directory names, repository-relative links, eval-fixture shape and coverage, OpenAI metadata, and published-file hygiene | That an agent follows the guidance or that an analysis is statistically correct |
| Optional `vizkit` smoke check | Matplotlib can import the package, load the three named styles, and create a small test figure | Readability at a target display size, appropriate chart choice, or truthfulness of a user chart |
| Behavioral eval fixtures | Prompts and qualitative expected-output criteria for routing and reasoning | A score, comparison against a baseline agent, or a general effectiveness guarantee |

Run the static/package check with:

```bash
python3 -m pip install pyyaml matplotlib
python3 validate_bundle.py
```

The validator does not execute the prompts in `skills/*/evals/evals.json`. A real evaluation requires an external harness, a specified model/client configuration, and an auditable comparison procedure. No behavioral score is claimed by this repository.

The optional `vizkit` helpers are implementation aids for Matplotlib styling. They do not decide whether a chart is appropriate or whether a finding is supported.
