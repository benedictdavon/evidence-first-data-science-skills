# Small multiples

Small multiples should reduce complexity, not create many tiny crowded plots.

## Decide first

- what is shared;
- panel identity;
- magnitude vs shape comparison;
- shared/free axes;
- temporal tick precision.

## Layout

- consistent panel dimensions;
- common y scale for magnitude comparison;
- common x scale for elapsed-time comparison;
- stable panel labels;
- shared row/column headings where possible;
- only bottom row needs full x labels in many grids;
- only outer/first-column panels need repeated y ticks when still clear;
- prefer figure-level labels over repeated axis titles;
- light gridlines;
- avoid long titles inside every axes.

## Time ticks

Prefer deliberate locators/formatters:
- hours when date is obvious from panel context;
- date + time only where needed;
- avoid repeated full ISO timestamps.

## Split the figure when

- panels are too small;
- all labels require rotation/overlap;
- metrics need incompatible scales;
- different subsets answer different questions.
