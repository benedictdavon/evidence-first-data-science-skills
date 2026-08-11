# Split safety

## Ask first: what is new at deployment time?

- new independent row → row split may be defensible;
- new session from a known subject → session/group split;
- new subject → subject split;
- new room/device/AP → corresponding environment/device split;
- future data → time split;
- combinations → preserve the hardest relevant boundary.

## Leakage audit

List columns that can identify/proxy:
- subject;
- session/recording;
- room;
- device/AP/radio pair;
- file/path;
- timestamp/date;
- experiment condition;
- label timing;
- route/site.

Check whether overlapping windows share raw samples across proposed folds.

## Learned operations inside training folds

- imputation;
- scaling;
- PCA;
- feature selection;
- learned embeddings;
- target encoding;
- resampling;
- augmentation;
- threshold optimization;
- calibration;
- hyperparameter tuning.

## Final test discipline

A locked final test set is for final reporting. If repeated inspection changes decisions, it is functioning as validation data.
