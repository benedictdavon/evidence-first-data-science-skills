---
name: data-science-workflow
description: Use this skill for dataset inspection, EDA, feature work, experiments, threshold or rule evaluation, and model building when methodological correctness matters. Apply an evidence-first sequence, preserve raw data, prevent group, session, and time leakage, protect evaluation data before learned transforms, use numeric summaries before plots, keep notebook steps idempotent, and route charts to analytical-data-visualization or explanatory-data-visualization according to purpose.
---

# Data Science Workflow

Follow:

**structure → evaluation safety → statistics → visualization → modeling/diagnostics → conclusions**

Do not jump ahead.

## Non-negotiables

- Load raw data once into an immutable object such as `df_raw`. Transform copies such as `df_clean`, `df_features`, or `train_df`.
- Before modeling, threshold tuning, feature selection, or learned preprocessing, isolate evaluation data.
- Fit imputation, scaling, PCA, feature selection, resampling, augmentation, learned transforms, calibration, and threshold optimization only on training data/folds.
- Treat grouped/time/session/windowed data as dependent until leakage is ruled out.
- State assumptions before dropping rows, filling nulls, filtering, relabeling, clipping, smoothing, or changing timezones.
- Keep notebook cells small and idempotent: one question → one visible result.
- Prefer existing project modules over copy-pasted notebook utilities.
- Do not write databases, create output folders, extract archives, or save derived datasets unless an explicit write gate exists and defaults to `False`.
- Do not claim a non-trivial chart is polished without inspecting the render.

## Stage 0 — Frame the question

Start with a short markdown cell:

- dataset/source and time range;
- unit of analysis;
- target/outcome, if any;
- candidate grouping keys: subject, session, recording, room, AP/device, route, file, timestamp;
- intended evaluation setting: within-session, cross-session, cross-subject, cross-room, cross-device, future-time, or unknown;
- metric that would matter if this becomes a model.

If target/evaluation setting is unclear, proceed with read-only inspection and state the uncertainty.

## Stage 1 — Structure and sanity first

Inspect, in order:

1. shape and representative rows;
2. dtypes and memory;
3. missingness and cardinality;
4. duplicate rows and identifiers;
5. timestamp/index range, ordering, gaps, and timezone;
6. impossible/sentinel/empty values;
7. target labels and possible leakage metadata;
8. grouping/session keys that must stay intact.

Then summarize findings in plain language before deeper statistics.

Read [notebook cell patterns](references/notebook-cell-patterns.md) when writing the initial inspection cells.

## Stage 1B — Evaluation-safety gate

If model/rule/threshold performance or generalization will be reported, define the evaluation boundary before deeper feature exploration.

Choose the split from the deployment question:

- i.i.d. only when rows are truly independent;
- stratified when independent rows require class balance;
- group split for shared subject/session/file/room/device/route/recording;
- time split when future performance matters;
- stratified-group split when group isolation and label balance both matter.

Lock the final test set. Do not repeatedly use it to choose features, thresholds, transforms, or models.

For sensing and overlapping-window data, default to session/group isolation.

Read [split safety](references/split-safety.md) before splitting grouped or time-dependent data.

## Stage 2 — Numeric evidence before plots

Do not begin with a heatmap, pairplot, or dashboard.

Establish with numbers:

- numeric summaries and robust distribution statistics;
- categorical/key frequencies;
- target balance;
- per-group counts and class balance;
- group/session differences;
- missingness by group;
- outlier counts and explicit thresholds;
- sampling rate, overlap, gaps, session length, transition frequency for time series;
- correlations only as an initial signal, not causal proof.

State what the numbers imply and what visualization question they justify.

## Stage 3 — Visualization gate

Before a non-trivial figure, define:

```text
Question:
Unit of analysis:
Primary comparison:
Variables + units:
Grouping/time structure:
Uncertainty/sample size that matters:
Intended use:
```

### Use `analytical-data-visualization` by default

Use it for:
- EDA;
- experiment notebooks;
- engineering diagnostics;
- model evaluation;
- time series/sensing;
- ablations;
- scientific/thesis/paper figures;
- technical reports;
- any plot used to inspect or verify evidence.

Analytical figures normally use descriptive titles.

### Use `explanatory-data-visualization` only after the finding is established

Use it when:
1. numerical/analytical evidence already supports the finding;
2. the purpose is communication, not discovery;
3. audience and medium are known enough to choose emphasis.

Typical cases:
- stakeholder presentation;
- project update;
- executive one-pager;
- slide deck;
- communication-focused report.

Do not promote an uncertain pattern into a takeaway headline.

## Stage 4 — Modeling and diagnostics

After evaluation design is locked:

- keep preprocessing fold-safe;
- tune only on training/validation data;
- report metrics appropriate to target and imbalance;
- report variability across relevant subjects/sessions/environments, not only pooled performance;
- inspect failure modes by group/environment/time;
- compare with a meaningful baseline;
- distinguish selection metrics from final test metrics.

For repeated experiments, keep a concise manifest:
- data version/scope;
- split;
- features;
- model/rule version;
- seed;
- metric;
- output artifact.

## Stage 5 — Conclusions and next actions

End with:

- what the data contains;
- what is notable;
- what is suspicious/needs cleaning;
- data-quality caveats;
- split/evaluation risks;
- evidence supporting main conclusions;
- next 3 concrete actions.

Separate:
- **observations**;
- **interpretations**;
- **decisions**.

## Anti-patterns

Do not:
- call `describe()` before dtype/null/duplicate checks;
- random-split dependent windows/sessions/subjects/time series;
- fit transforms on all data;
- resample/augment before splitting;
- silently `dropna()` or `fillna(0)`;
- mutate raw data;
- rely on hidden notebook execution order;
- use plots instead of basic numeric evidence;
- create takeaway headlines before the evidence exists;
- treat an uninspected render as finished.
