# Data quality and provenance

## Preserve source identity

Record enough information to reconstruct what entered the analysis:

- source URI, path, query, or collection system;
- dataset/snapshot/version identifier and retrieval time;
- checksum when practical for stable files;
- acquisition scope, timezone, units, and responsible collection process;
- transformations from source to each material output;
- code revision and environment/dependency identity.

Keep raw inputs unchanged or use a stable read-only source. For streaming, remote, or very large data, preserve snapshot/query/version identity rather than requiring one in-memory copy.

Preserve source identity without copying personal or protected identifiers into notebooks, logs, filenames, or derived artifacts. Follow the applicable access, minimization, retention, and disclosure requirements for sensitive data.

## Apply a fit-for-purpose quality gate

Check what can change the requested conclusion:

- schema, type, unit, valid category, and range;
- primary/key uniqueness and duplicate meaning;
- missingness and sentinel conventions;
- timestamp order, gaps, sampling, timezone, and clock changes;
- label provenance and timing;
- coverage and quality by relevant group, site, device, or period.

Distinguish a formatting anomaly from a measurement or collection limitation. Do not continue to modeling when the target cannot be defined reliably, key units are unknown, or source identity cannot be established well enough to reproduce the scope.

## Handle missing data explicitly

1. Quantify missingness by variable and relevant group/time.
2. Investigate collection and recording reasons where available.
3. State the assumptions under which complete-case analysis, indicator methods, single imputation, or multiple imputation would answer the question.
4. Fit learned imputation only inside the training boundary.
5. Compare defensible alternatives when the conclusion depends on the missing-data assumption.

Do not use multiple imputation as a universal default. Do not convert an absence to zero unless zero is the documented measurement meaning.

## Triage unusual observations

- **Demonstrable data error:** correct from a reliable source or exclude with a recorded reason.
- **Valid extreme observation:** retain unless a prespecified scope rule excludes it; consider robust summaries or models.
- **Ambiguous observation:** retain a traceable flag and compare results with defensible treatments.

Do not delete observations solely because they exceed a generic standard-deviation or IQR cutoff.

## Record decisions

For each material correction, exclusion, relabeling, timezone change, clipping rule, or derived field, record:

- rule and rationale;
- affected count and identifiers where appropriate;
- whether the rule was prespecified or chosen after inspection;
- sensitivity result if an alternative is plausible.

Keep logs free of secrets and identifying data. A decision log should identify changes without duplicating protected raw records.

See the [research foundations](../../../RESEARCH_FOUNDATIONS.md#provenance-data-quality-and-reproducibility) for evidence, limitations, and implementation mapping.
