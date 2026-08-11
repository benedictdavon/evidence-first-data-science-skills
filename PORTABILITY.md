# Portability

Product locations and commands in this document were checked on 2026-08-11. Agent clients evolve, so prefer their current documentation or the installer over hard-coded paths in automation.

## Portable skill contract

Every skill uses the open Agent Skills layout:

```text
skills/
└── skill-name/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    ├── examples/
    └── evals/
```

The [Agent Skills specification](https://agentskills.io/specification) requires `name` and `description`. It also defines optional `license`, `compatibility`, and `metadata` fields plus experimental `allowed-tools`. This repository intentionally uses only the required fields so the behavioral contract remains small and portable:

```yaml
---
name: skill-name
description: What the skill does and when it should trigger.
---
```

This is a repository policy, not a claim that optional specification fields are invalid.

## Optional host metadata

`agents/openai.yaml` provides OpenAI interface metadata such as a display name and starter prompt. It does not replace or modify the portable `SKILL.md` instructions. Other clients can ignore it.

Keep required behavior in `SKILL.md` or its directly linked references. Do not make the workflow depend on host-specific metadata, implicit global instructions, or `vizkit`.

## Recommended installation

Use the open [`skills` CLI](https://github.com/vercel-labs/skills) to discover and install selected skills for supported agents:

```bash
npx skills add benedictdavon/evidence-first-data-science-skills
```

Check the CLI's current supported-agent list before scripting a destination path.

## Verified discovery locations

The following locations come from current official product documentation:

| Agent | Project scope | User scope | Source |
|---|---|---|---|
| Codex | `.agents/skills/` in the working directory or repository ancestry | `$HOME/.agents/skills/` | [OpenAI](https://developers.openai.com/codex/build-skills) |
| GitHub Copilot | `.github/skills/`, `.claude/skills/`, or `.agents/skills/` | `~/.copilot/skills/` or `~/.agents/skills/` | [GitHub](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) |
| Claude Code | `.claude/skills/<skill-name>/SKILL.md` | `~/.claude/skills/<skill-name>/SKILL.md` | [Anthropic](https://code.claude.com/docs/en/skills) |

For other clients, including Cursor and Gemini CLI, use the current client documentation or let the `skills` CLI choose the destination. This repository does not freeze unverified paths into its compatibility contract.

## Repository instructions versus skills

Repository instructions should contain short rules that apply to nearly every task. These skills contain task-specific workflows and should load only when their descriptions match the request. Keeping them as skills preserves progressive disclosure and lets users install each workflow independently.

## Compatibility policy

- Keep required behavior in portable `SKILL.md` files and directly linked references.
- Keep host-specific metadata optional and isolated under `agents/`.
- Add optional specification frontmatter only for a concrete compatibility need.
- Do not require `vizkit`; treat it as an optional implementation aid.
- Validate each skill independently and test both positive and negative trigger behavior.
- Re-check dated product paths before changing installation automation.
