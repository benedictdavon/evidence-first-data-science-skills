# Changelog

## 1.3.1 — 2026-12-22

- Added one rule to `data-science-workflow`: calculate every reported number with code and write it from that code. This makes figures traceable and repeatable. In a small local test it changed how figures were produced but did not improve accuracy.

## 1.3.0 — 2026-12-15

- Shortened the three entry points and moved extended methods into task-specific references. Kept checks for pairing, provenance, time of availability and defensible claims in the main instructions.
- Removed the custom installer in favor of the standard `skills` CLI and documented manual copying as the fallback.
- Reworked the data-science workflow around provenance, evaluation boundaries, decision-relevant metrics, uncertainty, and robustness checks.
- Qualified context-dependent guidance for nested resampling, imbalanced metrics, sample size, outliers, chart axes, and explanatory titles.
- Expanded analytical and explanatory visualization safeguards for dependence, aggregation, normalization, accessibility, and claim integrity.
- Expanded all trigger suites with positive, boundary, routing, and negative cases.
- Strengthened validation for YAML structure, Markdown links, eval coverage, metadata, and optional Matplotlib checks.
- Replaced the bibliography with a source-to-guideline evidence map and updated current portability guidance.

## 1.0.0

- Added three independently installable Agent Skills.
- Separated analytical exploration from explanatory communication.
- Added leakage safeguards, render-based visual QA, references, examples, and eval fixtures.
- Added `npx skills` installation instructions and cross-agent metadata.
- Added optional Matplotlib helpers under `vizkit/`.
