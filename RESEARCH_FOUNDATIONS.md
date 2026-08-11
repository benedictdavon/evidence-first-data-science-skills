# Research foundations

This document records the standards, platform documentation, style guides, and research papers used when defining the three skills.

## Agent Skills format and installation

### Open Agent Skills specification

The repository structure and `SKILL.md` frontmatter follow the open Agent Skills specification. The specification defines `name` and `description` as required fields and supports optional scripts, references, and assets.

- [Agent Skills](https://agentskills.io/)
- [Specification](https://agentskills.io/specification)
- [Skill creation guidance](https://agentskills.io/skill-creation/best-practices)
- [Description guidance](https://agentskills.io/skill-creation/optimizing-descriptions)

### `skills` CLI

The repository uses the standard `skills/<name>/SKILL.md` layout recognized by the `skills` CLI. The CLI supports listing, selective installation, global installation, updates, removal, and temporary use.

- [`vercel-labs/skills`](https://github.com/vercel-labs/skills)

### Agent documentation

- [OpenAI Codex: Agent Skills](https://developers.openai.com/codex/build-skills)
- [OpenAI Codex: AGENTS.md](https://developers.openai.com/codex/agent-configuration/agents-md)
- [GitHub Copilot: Add Agent Skills](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills)
- [Claude Code: Extend Claude with skills](https://code.claude.com/docs/en/skills)

## Chart selection

The analytical visualization skill selects charts by comparison task rather than by visual style. Its task categories draw on the Financial Times Visual Vocabulary, including deviation, correlation, ranking, distribution, change over time, magnitude, and part-to-whole relationships.

- [Financial Times Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary)

## Hierarchy, typography, labels, and color

The following style guides informed the rules for hierarchy, labeling, layout, accessibility, and semantic color:

- [Urban Institute Data Visualization Style Guide](https://urbaninstitute.github.io/graphics-styleguide/)
- [Datawrapper: Colors in data visualization style guides](https://www.datawrapper.de/blog/colors-for-data-vis-style-guides)
- [Datawrapper: Emphasize with color](https://www.datawrapper.de/blog/emphasize-with-color-in-data-visualizations)
- [Datawrapper: Text in data visualizations](https://www.datawrapper.de/blog/text-in-data-visualizations)
- [UK Government: Accessible data visualization](https://docs.data-community.publishing.service.gov.uk/analysis/best-practice/accessible-data/)

The resulting rules use restrained context colors, deliberate highlighting, direct labels where practical, and redundant encoding when color alone is insufficient.

## Analytical and explanatory charts

The separation between analytical and explanatory visualization reflects a difference in purpose:

- analytical charts support inspection, comparison, and diagnosis;
- explanatory charts communicate a finding that has already been established.

The title and emphasis guidance also draws on the distinction between descriptive chart titles and takeaway-oriented slide titles discussed by Storytelling with Data.

- [Transforming slide titles](https://www.storytellingwithdata.com/blog/2020/3/5/transforming-slide-titles)
- [Let's improve this graph](https://www.storytellingwithdata.com/blog/2021/1/10/lets-improve-this-graph)

## Text, annotation, and arrangement

### Stokes et al.

*Striking a Balance: Reader Takeaways and Preferences when Integrating Text and Charts* reports that annotation quality depends on semantic content and placement, not simply the amount of text.

- [arXiv:2208.01780](https://arxiv.org/abs/2208.01780)

### Xiong et al.

*Visual Arrangements of Bar Charts Influence Comparisons in Viewer Takeaways* shows that chart arrangement changes the comparisons viewers are likely to make.

- [arXiv:2108.06370](https://arxiv.org/abs/2108.06370)

### EmphasisChecker

EmphasisChecker examines alignment between visual prominence and textual emphasis. This supports the requirement that titles, annotations, and visual emphasis point to the same evidence.

- [arXiv:2307.13858](https://arxiv.org/abs/2307.13858)

## Matplotlib styles

Matplotlib supports reusable `.mplstyle` files, temporary style contexts, and style composition. The optional `vizkit` package uses those mechanisms rather than changing global plotting defaults permanently.

- [Matplotlib: Customizing with style sheets and rcParams](https://matplotlib.org/stable/users/explain/customizing.html)

## Applying style guides

Visualization guidance still requires judgment about audience, medium, data structure, and analytical purpose. Research on visualization style guides describes the tradeoff between standardization and local flexibility.

- [arXiv:2607.29645](https://arxiv.org/abs/2607.29645)

The skills define decision rules and QA checks instead of prescribing one palette, figure size, or title format for every chart.
