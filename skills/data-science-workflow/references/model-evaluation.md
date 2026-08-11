# Model evaluation

## Decide whether modeling is justified

Defer or simplify modeling when:

- the target, intended use, or decision is undefined;
- label validity or feature timing cannot be established;
- no evaluation boundary represents intended use;
- effective independent support is too small for credible selection and evaluation;
- a simple summary or rule answers the decision without material model benefit.

Do not use a fixed row-count or events-per-predictor cutoff. Explain the limiting design, event support, uncertainty, or decision value.

## Choose metrics from the decision

State:

- outcome prevalence or base rate;
- relative cost of false positives and false negatives;
- whether ranking, calibrated probability, or a fixed action is required;
- relevant capacity, safety, sensitivity, or workload constraint.

For imbalanced classification, accuracy alone is usually insufficient. Report the confusion counts or rates at the operating point and metrics aligned with the task. Precision-recall views are often informative for rare positive classes; ROC metrics are not categorically invalid.

For continuous outcomes, report error in decision-relevant units and inspect its distribution across the outcome range and relevant groups. Do not rely only on one pooled average.

## Separate three questions

1. **Discrimination/ranking:** can the score order cases usefully?
2. **Probability quality:** do predicted probabilities match observed frequencies well enough for their use?
3. **Operating point:** which threshold produces acceptable consequences?

Do not infer one property from another.

## Select thresholds safely

- Define the objective: cost, utility, sensitivity floor, alert capacity, or another decision rule.
- Choose the threshold on validation data or out-of-sample cross-validated predictions.
- Include threshold selection inside each selection fold when estimating the full procedure.
- Reserve the final test for reporting the frozen operating rule.
- Report threshold-specific confusion counts/rates and the prevalence of the evaluated population.

## Calibrate only when needed

Calibration matters when probability values drive interpretation or action. Fit the calibrator on data disjoint from base-model fitting or on appropriate out-of-sample predictions. Keep calibration inside the selection boundary and evaluate it on untouched predictions.

Do not require calibration for a rank-only task, and do not describe a calibrated model as accurate without separately evaluating discrimination and decision performance.

## Report the evaluated procedure

Document:

- data and intended-use boundary;
- baseline and candidate-selection process;
- preprocessing and feature-selection boundary;
- metric definitions and denominators;
- threshold and calibration procedure;
- uncertainty and relevant group/time results;
- final-test status and prior inspection;
- whether validation is internal, temporal/prospective, or external;
- limitations, untested shifts, and the supported transportability claim.

See the [research foundations](../../../RESEARCH_FOUNDATIONS.md#metrics-thresholds-and-calibration) for evidence and conditions behind these decisions.
