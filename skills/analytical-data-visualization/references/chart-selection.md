# Chart selection by analytical task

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

Do not infer full distribution shape from a box plot.

## Relationship

Use:
- scatter for two numeric variables;
- hexbin/density when overplotting hides structure;
- facets/encoding for a genuinely important third variable.

Add a fitted trend only when statistically justified.

## Composition

Use:
- 100% stacked bar when composition is the question;
- stacked bar when total + composition both matter.

If exact component comparison across groups is central, prefer grouped bars, dots, or small multiples.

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
