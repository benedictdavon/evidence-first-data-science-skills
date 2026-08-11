# Evidence, uncertainty, and robustness

## Define the claim and independent unit

State the estimand or practical quantity, population/scope, comparison, and independent unit. Report lower-level observations separately from subjects, sessions, sites, devices, or other independent units.

Use intervals, resampling, or models that respect the relevant dependence structure. Do not prescribe subject averaging, mixed models, cluster-robust methods, or hierarchical bootstrap universally; choose from the design and estimand.

## Report uncertainty and sample support

- Pair estimates with intervals or another uncertainty description when inference depends on precision.
- Name the interval/resampling method and unit resampled.
- Report effective independent `n`, event counts where relevant, and major imbalance.
- Treat wide intervals and unstable folds as evidence limits, not cosmetic problems.
- Avoid universal minimum-sample rules; relate model complexity and claim strength to actual support.

## Separate exploration and confirmation

Label whether a result was:

- prespecified or confirmatory;
- discovered during exploration;
- evaluated on untouched or new data;
- selected from many outcomes, subgroups, windows, transforms, or model specifications.

For a defined confirmatory family, apply an appropriate multiplicity strategy or justify why none is needed. Do not mechanically apply one correction to every exploratory notebook, and do not present the best-looking exploratory result as prespecified.

## Test consequential choices

Identify decisions that could materially change the conclusion, such as:

- inclusion/exclusion and missing-data rules;
- time windows, aggregation, and outcome definition;
- preprocessing and feature construction;
- model family, covariates, and threshold objective.

Rerun a small set of defensible alternatives. Use a broader multiverse or specification analysis only when the number and importance of reasonable choices justify it. Report which conclusions persist and which are fragile.

## Diagnose errors and components

- Review representative false positives, false negatives, large residuals, and abstentions.
- Summarize errors by relevant environment, device, site, subject/session, label quality, and time period.
- Show support counts and uncertainty for subgroup results.
- Use ablations to test whether a feature family, preprocessing step, or model component changes the result.
- Distinguish a data-quality failure, distribution shift, label ambiguity, and model limitation.

Do not claim fairness from a pooled score or require arbitrary subgroup slicing unrelated to intended use, legal constraints, or data support.

## Control claim strength

Use this ladder:

- **Observed:** directly visible or computed in the defined data.
- **Supported interpretation:** consistent with the design and uncertainty.
- **Decision:** action chosen from evidence plus stated costs/constraints.
- **Speculation:** plausible explanation not established by the analysis.

Name the tested generalization boundary. Do not replace “future period in one site” with “robust over time” or “new device” with “generalizes everywhere.”

See the [research foundations](../../../RESEARCH_FOUNDATIONS.md#uncertainty-multiplicity-and-robustness) for supporting evidence and limitations.
