# Security Policy

## Supported versions

The default branch and latest tagged release are supported.

## Reporting a vulnerability

Use GitHub's private security-advisory flow when available. Otherwise, use the contact information on the repository owner's profile. Do not report vulnerabilities in a public issue.

## Security notes

- Agent Skills are instruction-bearing content. Review every `SKILL.md`, script, and reference before installation.
- `validate_bundle.py` reads repository files and renders test figures with a temporary Matplotlib configuration. It does not modify personal skill directories or access the network.
- `vizkit` is optional and does not execute network or shell operations.
- Do not add secrets, credentials, private dataset samples, or identifying research data to evals or examples.
