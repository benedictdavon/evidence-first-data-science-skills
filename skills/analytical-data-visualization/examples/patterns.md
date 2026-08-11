# Analytical patterns

## Dense session time series

Weak:
- repeated y-axis title in every subplot;
- full date-time tick strings everywhere;
- tiny panels;
- heavy grids;
- session labels colliding with axes;
- oversized global title.

Better:
- metric names as column headings;
- shared figure/column axis labels;
- bottom-row time labels;
- concise session row labels;
- common scales for direct comparison;
- light grids;
- enough row height to inspect trajectories.

## Relative-to-reference

Title:
`Raw CSI level relative to D40`

Keep the reference `0 dB` explicit. A shaded reference range is useful only if analytically defined. Put the conclusion in surrounding analysis unless converting to explanatory communication.

## Gate diagnostics

Title:
`Sleep-epoch rejection by detection gate`

Use semantically stable colors and exact labels only where useful for diagnosis. Avoid a giant conclusion sentence above a diagnostic chart.

## Fixed threshold transfer

Title:
`Sleeping seconds above the D40 motion threshold`

Preserve denominator/scope and mark the reference/threshold clearly.
