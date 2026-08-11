# Portability

## Canonical format

Every skill follows the open Agent Skills structure:

```text
skills/
└── skill-name/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    ├── examples/
    └── evals/
```

`SKILL.md` uses only the required standard frontmatter:

```yaml
---
name: skill-name
description: What the skill does and when it should trigger.
---
```

The optional `agents/openai.yaml` files provide OpenAI UI metadata. They do not alter the portable workflow and can be ignored by other clients.

## Recommended installation

Use the open `skills` CLI so the same source can be installed to supported agents without maintaining duplicate vendor-specific trees:

```bash
npx skills add benedictdavon/evidence-first-data-science-skills
```

The CLI discovers `SKILL.md` files under the repository's `skills/` directory and installs selected skills into each target agent's expected location.

## Common discovery locations

| Agent | Project | Personal/global |
|---|---|---|
| Codex | `.agents/skills/` | `~/.codex/skills/` |
| GitHub Copilot | `.agents/skills/` | `~/.copilot/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Cursor | `.agents/skills/` | `~/.cursor/skills/` |
| Gemini CLI | `.agents/skills/` | `~/.gemini/skills/` |

Locations may change as clients evolve. Prefer the installer over hard-coding paths in automation.

## Repository-level instructions

The three skills are task-specific and should load only when relevant. Placing the full workflows in always-on repository instructions would load them for unrelated work and bypass progressive disclosure.

Use:

- repository instructions for short rules that apply to nearly every task;
- Agent Skills for these detailed data-science and visualization workflows.

## Compatibility policy

- Keep required behavior in portable `SKILL.md` files.
- Keep host-specific UI metadata optional and isolated under `agents/`.
- Avoid host-specific invocation controls in portable frontmatter.
- Do not require `vizkit`; treat it as an optional implementation aid.
- Validate every skill independently so users can install only the skill they need.
