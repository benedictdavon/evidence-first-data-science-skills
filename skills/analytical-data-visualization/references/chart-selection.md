# Chart selection by analytical task

## Contents

- [Magnitude and ranking](#magnitude--categorical-comparison)
- [Deviation and paired data](#deviation-from-reference)
- [Time and distributions](#change-over-time)
- [Relationships and composition](#relationship)
- [Dense matrices and model diagnostics](#dense-matrix--heatmap)
- [Dual axes and no-chart decisions](#dual-axes)

## Magnitude / categorical comparison

Use:
- sorted horizontal bar for many/long labels;
- vertical bar for a small number of short categories;
- dot plot for compact comparison when zero-baseline area is not central.

Avoid pie when ranking/precision is the task.

## Ranking

Sort deliberately unless domain/natural order carries meaning.

## Deviation from reference

Use:
- diverging bar;
- dot/difference plot around reference;
- paired slope/dumbbell for reference-vs-current or before-vs-after.

Mark the reference clearly.

## Paired and repeated observations

Preserve pairing when the question is within-unit change:

- connected points or slope/dumbbell plots for a manageable number of pairs;
- a distribution of within-unit differences when many connecting lines would become unreadable;
- faceted trajectories or summaries that retain subject/session identity for repeated time series.

Do not replace a paired comparison with two unrelated group summaries. Avoid dense “spaghetti” lines when they hide both individual and aggregate behavior.

## Change over time

Use:
- line for ordered progression;
- points + line when individual observations matter;
- event/reference bands for meaningful phases;
- small multiples for many sessions/subjects.

Do not connect known missing periods unless interpolation is intended and disclosed.

## Distribution

Use:
- histogram for shape;
- ECDF for robust distribution comparison;
- box plot for compact summary;
- box/violin + raw points when sample size permits and raw observations matter.

For small samples, favor visible observations and state `n`. Do not infer full distribution shape from a box plot or a smooth violin supported by few observations.

## Relationship

Use:
- scatter for two numeric variables;
- transparency, smaller marks, sampling, hexbin, or density when overplotting hides structure;
- facets/encoding for a genuinely important third variable.

Add a fitted trend only when statistically justified.

## Composition

Use:
- 100% stacked bar when composition is the question;
- stacked bar when total + composition both matter.

If exact component comparison across groups is central, prefer grouped bars, dots, or small multiples.

When a normalized view hides materially different totals, show absolute counts alongside it or annotate the denominators.

## Dual axes

Normally prefer a common scale, indexed series, aligned panels, or small multiples. Use dual axes only when both mappings are necessary, each scale is independently labeled, and axis ranges are not selected to imply a shared magnitude or relationship. State that the positions are decoded against different scales.

## Dense matrix / heatmap

Use only when:
- both axes are meaningful dimensions;
- color can represent the value without requiring high point precision;
- numeric summaries already justify the structure.

Do not use a heatmap merely because there are many columns.

## Model diagnostics

Choose from:
- confusion matrix;
- precision-recall / ROC where appropriate;
- calibration curve;
- residual plots;
- metric by subject/session/environment.

A pooled metric alone is not a diagnostic visualization.

Use precision-recall views when rare-positive performance is central, but do not treat them as a universal replacement for ROC, calibration, confusion counts, or operating-point metrics.

## When no chart is better

Use a compact table or numeric statement when the task is exact lookup, only one or two values matter, or a visual encoding would add no meaningful pattern or comparison.

See the [research foundations](../../../RESEARCH_FOUNDATIONS.md#graphical-perception-and-analytical-displays) for evidence and conditions behind these choices.
