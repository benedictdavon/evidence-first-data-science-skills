# Evidence-First Data Science Skills

This repository contains three Agent Skills for evidence-first data analysis and visualization. The skills separate methodological work from chart design and presentation, so exploratory findings are not presented as conclusions before they have been tested.

The skills follow the open [Agent Skills specification](https://agentskills.io/specification) and can be installed independently.

## Skills

| Skill | Scope |
|---|---|
| [`data-science-workflow`](skills/data-science-workflow/) | Dataset inspection, exploratory analysis, leakage-safe evaluation, feature work, experiments, threshold evaluation, and modeling |
| [`analytical-data-visualization`](skills/analytical-data-visualization/) | Charts for exploration, diagnostics, experiments, model evaluation, time series, sensing data, and technical or scientific reports |
| [`explanatory-data-visualization`](skills/explanatory-data-visualization/) | Charts for presentations, stakeholder updates, one-pagers, and reports after the underlying finding has been established |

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

## Validation

Run the repository checks with:

```bash
python3 -m pip install pyyaml
python3 validate_bundle.py
```

The validator parses all YAML, checks frontmatter, directory names, repository-relative Markdown links, eval structure and coverage, OpenAI metadata, and repository hygiene. If Matplotlib is installed, it also exercises the optional styles and helpers; otherwise that check is skipped. Continuous integration installs Matplotlib and checks that the `skills` CLI discovers all three skills.

## Optional Matplotlib helpers

[`vizkit/`](vizkit/) contains role-based colors, composable `.mplstyle` files, and a small set of formatting helpers. It is not required by any skill.

## Documentation

- [Portability](PORTABILITY.md)
- [Research foundations](RESEARCH_FOUNDATIONS.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## License

Licensed under Apache-2.0. See [LICENSE](LICENSE).
