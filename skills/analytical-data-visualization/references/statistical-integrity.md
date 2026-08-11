# Statistical integrity

## Unit of analysis

Many windows from one session do not become many independent sessions.

Distinguish when relevant:
- observations/windows;
- sessions;
- subjects;
- rooms/devices.

## Aggregation

Before plotting an aggregate, know:
- aggregation level;
- statistic;
- denominator;
- missing-data rule.

Do not average percentages blindly when denominators differ materially.

## Uncertainty

Show uncertainty when inference depends on it.

Options:
- confidence/bootstrap interval;
- IQR;
- raw observations;
- distribution;
- variation across sessions/subjects.

Do not add decorative error bars with unknown meaning.

## Axes

### Bars
Start from zero when encoding absolute magnitude. For deviations, use the meaningful reference baseline explicitly.

### Lines
Non-zero limits can be appropriate for variation but must be explicit and not selected to manufacture drama.

### Log
Use when multiplicative structure/extreme dynamic range justifies it. Label it.

## Time

- sort timestamps;
- verify timezone;
- show gaps;
- match tick density to temporal resolution;
- preserve proportional spacing when elapsed intervals differ.

## Small multiples

Use common y scales when comparing magnitude.

Free scales are allowed for shape comparison, but disclose this.

## Transformations

Make normalization, standardization, smoothing, clipping, winsorization, baseline subtraction, or log/dB conversion clear.
