# Split safety

## Start from intended use

Ask: **what will be new when this procedure is used?**

| Intended novelty | Minimum boundary to test |
|---|---|
| independent row from the same process | row split, only if independence is defensible |
| new session or recording | session/recording split |
| new subject, site, route, room, or device | corresponding group split |
| future observations | chronological backtest |
| several kinds of novelty | preserve the combination that represents intended use when support allows |

Do not weaken the intended-use boundary merely to obtain balanced folds. Stratification may improve class balance only after group isolation and chronology are preserved.

Check observation, independent-unit, and event support in every proposed fold. When the intended combination yields empty or highly unstable folds, report that limitation and choose among a simpler prespecified comparison, repeated defensible grouped splits, more data, or no stable performance claim. If the data cannot test a desired deployment boundary, test the closest defensible boundary and name the untested shift explicitly.

## Audit leakage paths

List columns or metadata that identify or proxy:

- target or post-outcome information;
- subject, session, site, device, route, file, or experiment condition;
- timestamp, collection batch, or label timing;
- manual review or downstream intervention.

For windowed data, verify whether folds share raw samples, adjacent context, derived aggregates, or labels from the same event. Split before window generation when that is the safest way to prevent overlap.

## Keep selection inside the boundary

Anything chosen using outcomes or predictive performance belongs inside training/selection data:

- missing-data handling and learned imputation;
- scaling, encoding, PCA, embeddings, and feature construction;
- feature selection and target encoding;
- resampling, augmentation, class weighting choices, and synthetic data generation;
- model and hyperparameter choice;
- probability calibration;
- operating-threshold choice.

Use pipelines or equivalent encapsulation where possible. Fixed transformations based only on external domain definitions may be applied consistently, but document them and confirm they do not encode evaluation outcomes.

## Choose the outer evaluation

Use one of these designs:

- **Untouched final test:** select everything on training/validation data, then evaluate once.
- **Nested evaluation:** use an inner loop for selection and an outer loop for estimating the selected procedure when limited data must serve both purposes.
- **Prospective or external evaluation:** freeze the procedure, then evaluate on later or independently collected data.

Do not mandate nested cross-validation when a genuine untouched test set already provides the outer evaluation. Do not call repeatedly inspected test data “final.”

## Design temporal backtests

Specify:

- forecast or deployment horizon;
- rolling versus expanding training window;
- cutoff dates and number of backtest periods;
- whether equal spacing is required by the chosen splitter;
- gaps or purging needed for overlapping windows, delayed labels, or adjacent leakage;
- policy for irregular sampling and missing periods.

Train only on information available before each prediction time. Report which future period was tested and avoid treating one chronological split as evidence of robustness to every future shift.

## Qualify generalization

Name the boundary actually evaluated: new subject, new session, future time, new device, new site, or another condition. Compare relevant train/evaluation distributions and support counts. A held-out score supports only the tested conditions and scope.

See the [research foundations](../../../RESEARCH_FOUNDATIONS.md#evaluation-boundaries-and-model-selection) for evidence and limitations behind these rules.
