# Evidence-First Data Science Skills

This repository contains three installable Agent Skills for evidence-first data analysis and visualization. I authored the operational guidance, bundle validator, and optional Matplotlib helpers; the repository does not contain a model, dataset, benchmark, or empirical claim that an agent will produce statistically valid conclusions automatically.

The skills follow the open [Agent Skills specification](https://agentskills.io/specification) and can be installed independently.

## Choose a skill

| Skill | Scope |
|---|---|
| [`data-science-workflow`](skills/data-science-workflow/) | Dataset inspection, provenance, leakage-safe evaluation, feature work, experiments, threshold evaluation, and modeling. **Use case:** a repeated-measures dataset needs a defensible split and uncertainty plan. |
| [`analytical-data-visualization`](skills/analytical-data-visualization/) | Charts for exploration, diagnostics, experiments, model evaluation, time series, sensing data, and technical reports. **Use case:** a sensor series has irregular gaps and the current line chart hides them. |
| [`explanatory-data-visualization`](skills/explanatory-data-visualization/) | Charts for presentations, stakeholder updates, one-pagers, and reports after a finding is established. **Use case:** a supported comparison needs a self-contained stakeholder slide with scope and denominators. |

## Workflow

```text
question → provenance and quality → evaluation boundary → evidence
         → analytical visualization → modeling and diagnostics
         → robustness → explanatory communication
```

Use `analytical-data-visualization` when a chart is part of the analysis. Use `explanatory-data-visualization` when the analysis is complete and the chart is intended to communicate a supported conclusion.

## Installation

Installation uses the open [`skills`](https://github.com/vercel-labs/skills) CLI.

List the skills without installing them:

```bash
npx skills add benedictdavon/evidence-first-data-science-skills --list
```

Install interactively:

```bash
npx skills add benedictdavon/evidence-first-data-science-skills
```

Install all three skills:

```bash
npx skills add benedictdavon/evidence-first-data-science-skills --all
```

Install one skill:

```bash
npx skills add benedictdavon/evidence-first-data-science-skills \
  --skill data-science-workflow
```

Replace the skill name with `analytical-data-visualization` or `explanatory-data-visualization` as needed.

Install all three in the user scope:

```bash
npx skills add benedictdavon/evidence-first-data-science-skills --all --global
```

Install for specific agents:

```bash
npx skills add benedictdavon/evidence-first-data-science-skills \
  --skill '*' \
  --agent codex \
  --agent claude-code \
  --agent github-copilot
```

Use one skill without installing it:

```bash
npx skills use \
  benedictdavon/evidence-first-data-science-skills@data-science-workflow
```

See the [`skills` CLI documentation](https://github.com/vercel-labs/skills#supported-agents) for the current agent list and installation paths.

## Repository layout

```text
evidence-first-data-science-skills/
├── skills/
│   ├── data-science-workflow/
│   ├── analytical-data-visualization/
│   └── explanatory-data-visualization/
├── vizkit/
├── validate_bundle.py
└── README.md
```

Each skill contains a `SKILL.md` file and supporting references or eval fixtures. The `agents/openai.yaml` files provide optional OpenAI interface metadata; the skill instructions remain standard Agent Skills files.

## Manual installation

If the `skills` CLI is unavailable, copy the required directory under `skills/` to the skill directory used by the target agent.

## Validation and evidence boundaries

Run the full local bundle check in an isolated environment with:

```bash
python3 -m venv .venv
. .venv/bin/activate
python3 -m pip install pyyaml matplotlib
python3 validate_bundle.py
```

The validator performs **static/package checks**: YAML parsing, skill frontmatter and names, repository-relative Markdown links, eval-fixture schema and trigger coverage, OpenAI metadata, the optional `vizkit` runtime smoke check, and repository hygiene. A pass means the checked files are structurally consistent; it is not a model-quality or statistical-validity result.

The JSON files under each `skills/*/evals/` directory are **behavioral evaluation fixtures**. They describe prompts, expected reasoning, and positive/negative routing cases for an external harness. This repository does not ship an executed harness or a pass rate, so fixture presence must not be presented as evidence that an agent behaved correctly. See [validation scope](docs/validation-scope.md).

If Matplotlib is not installed, the validator skips the optional `vizkit` runtime check. A PyYAML-only environment is enough for the static checks, but the command above is the reproducibility path for the full local validation. Continuous integration installs both dependencies and checks that the `skills` CLI discovers all three skills. The [Validate skills workflow](.github/workflows/validate.yml) is configured for the repository; the linked [historical successful run](https://github.com/benedictdavon/evidence-first-data-science-skills/actions/runs/31464417397) is not a result of the current unpushed changes.

## Optional Matplotlib helpers

[`vizkit/`](vizkit/) contains role-based colors, composable `.mplstyle` files, and a small set of formatting helpers. It is not required by any skill.

## Documentation

- [Portability](PORTABILITY.md)
- [Research foundations](RESEARCH_FOUNDATIONS.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## License

Licensed under Apache-2.0. See [LICENSE](LICENSE).
