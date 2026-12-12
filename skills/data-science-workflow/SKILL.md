---
name: data-science-workflow
description: Use this skill when inspecting or analyzing a dataset, preparing features, designing predictive or threshold evaluation, comparing models, or deciding whether modeling is justified. Apply it to data quality, provenance, leakage, group/session/time-aware evaluation, uncertainty, robustness, and evidence-supported conclusions. Do not use it merely to restyle an established chart, perform a narrow deterministic lookup/count with no interpretive decision, extract data without analysis, or rewrite unrelated prose.
---

# Data Science Workflow

Follow:

**frame → provenance and quality → evaluation boundary → evidence → visualization → justified modeling → robustness → conclusions**

Do not treat this sequence as a requirement to finish every stage. Stop, simplify, or decline modeling when the evidence cannot support it.

## Non-negotiables

- Preserve input identity through unchanged raw inputs or a stable read-only source. Record source, version or checksum when practical, acquisition context, and transformations; a variable named `df_raw` is not provenance. Do not duplicate sensitive identifiers merely to establish lineage.
- Define the unit of analysis, intended-use setting, and independent evaluation unit before reporting performance.
- Keep every learned or outcome-selected operation inside the training/selection boundary, including imputation, feature selection, resampling, calibration, and threshold choice.
- Treat subjects, sessions, sites, devices, time periods, and overlapping windows as dependent until independence is justified.
- Do not silently drop, impute, clip, relabel, smooth, or exclude observations.
- Label exploratory findings separately from confirmatory tests and final evaluation.
- Report effective independent sample size and uncertainty at the level supported by the design.
- Weaken, qualify, or decline a claim when data quality, sample support, evaluation design, or distribution shift makes it unreliable.
- Organize notebook steps to rerun safely; do not rely on hidden execution order.
- Do not write databases, extract archives, or save derived data unless an explicit write gate exists and defaults to `False`.

## 0. Frame the decision

Record:

- source, scope, and time range;
- decision or question;
- unit of observation and unit of analysis;
- target/outcome and how it was measured, if any;
- candidate dependence keys: subject, session, site, device, file, route, or time;
- what will be new at intended use;
- costs of relevant errors and the metric or evidence that would affect the decision.

If the target or intended-use setting is unclear, continue only with read-only inspection and state what remains undefined.

## 1. Establish provenance and data quality

Run a low-cost quality gate before relying on downstream results:

1. identify source/version and preserve raw input;
2. inspect schema, types, units, keys, and representative rows;
3. quantify missingness, duplicates, invalid/sentinel values, and ranges;
4. inspect timestamps, ordering, gaps, sampling, and timezone where relevant;
5. inspect target construction and columns that may reveal it;
6. compare counts and quality by relevant group or time period;
7. record every correction, exclusion, or scope rule.

Use simple diagnostic plots whenever they answer the next inspection question. Do not begin with a polished dashboard before understanding structure and quality.

Read [data quality and provenance](references/data-quality-and-provenance.md) for missing-data, outlier, lineage, and stop decisions. Read [notebook cell patterns](references/notebook-cell-patterns.md) when implementing the gate.

## 2. Protect the evaluation boundary

If model, rule, threshold, or generalization performance will be reported:

1. ask what entity or period will be new at intended use;
2. select the group, site, device, session, time, or combined boundary that represents intended use;
3. check raw-sample overlap and label timing;
4. reserve an outer evaluation or untouched final test before outcome-guided exploration;
5. fit and select only within training/validation data;
6. treat class stratification as subordinate to dependence and chronology.

When you propose or review an evaluation design, say which tempting alternatives are invalid for this data and why (for example shuffled k-fold, row-random splits, or a split after windowing), and state which entities or time period the resulting estimate will cover. A reader who only sees the recommended design may still reach for the default splitter.

Check class/event support in every proposed fold. If a defensible boundary produces empty or unstable folds, simplify the comparison, repeat a justified grouped design, gather support, or decline a stable performance claim; do not weaken the intended-use boundary merely to make metrics computable.

Use nested evaluation when the same limited data must support both selection and an estimate of the selected procedure. It is not required when a genuinely untouched final test provides that estimate.

Read [split safety](references/split-safety.md) before splitting grouped, windowed, or temporal data.

## 3. Quantify and inspect evidence

Choose summaries from the question, not a fixed ritual. Consider:

- counts, denominators, and class/event prevalence;
- robust distribution summaries and raw observations;
- per-group or per-period variation;
- missingness and exclusions by group/time;
- paired or repeated-measure differences;
- sampling gaps, overlap, and transition frequency;
- effect estimates and uncertainty at the supported level.

Use correlation as descriptive evidence, not causal proof. State what is observed, what remains uncertain, and which plot or analysis would discriminate among plausible explanations.

For charts used to inspect or verify evidence, route to `analytical-data-visualization`. Use `explanatory-data-visualization` only after a defensible finding exists and the purpose is communication.

## 4. Decide whether and how to model

Model only when the target, intended use, independent evaluation support, and decision benefit are defined. Start with a meaningful simple baseline.

When modeling:

- select metrics from prevalence, error costs, and intended decisions;
- separate discrimination, probability quality, and operating-point performance;
- tune thresholds on validation or cross-validated predictions, never the final test;
- calibrate only when probability quality matters, using disjoint or out-of-sample predictions;
- compare pooled results with relevant group, environment, and time performance;
- distinguish selection results from final evaluation.

Read [model evaluation](references/model-evaluation.md) for metric, imbalance, calibration, threshold, and no-model decisions.

## 5. Test robustness and diagnose failures

- Report the number of independent units as well as lower-level observations.
- Make intervals, resampling, or models respect relevant clustering.
- Inspect errors by meaningful operating condition, group, and time with support counts.
- Test a small set of consequential, defensible cleaning, preprocessing, feature, or model alternatives.
- Use ablations to identify which components materially affect the result.
- Disclose confirmatory multiplicity strategy; label broad searches as exploratory.
- Do not claim fairness or universal robustness from one aggregate score.

Read [evidence, uncertainty, and robustness](references/evidence-uncertainty-and-robustness.md).

## 6. Reproduce and report

Keep a concise decision and experiment record:

- input identity and scope;
- code revision and environment/dependency identity;
- split definition and seed where applicable;
- transformations, features, and model/rule version;
- selection criterion, threshold/calibration procedure, and final metric;
- exclusions, deviations, sensitivity checks, and output artifact.

Restart and run the notebook in order when practical. A seed alone does not establish reproducibility.

End with:

- supported observations;
- interpretations and assumptions;
- decisions made;
- material limitations and possible shift;
- unresolved questions;
- next concrete actions.

## Anti-patterns

Do not:

- random-split dependent rows, windows, sessions, subjects, or future data;
- let the final test influence features, preprocessing, calibration, thresholds, or model choice;
- report lower-level rows as independent replicates;
- use accuracy alone when prevalence or error asymmetry makes it inadequate;
- delete outliers or missing values by automatic rule without investigation;
- present the best exploratory result as prespecified confirmation;
- claim a held-out result covers sites, devices, groups, or periods that were not tested;
- build a model when a simple summary or rule already answers the decision;
- promote an uncertain pattern into a takeaway headline;
- call a non-trivial chart polished without inspecting the render.
