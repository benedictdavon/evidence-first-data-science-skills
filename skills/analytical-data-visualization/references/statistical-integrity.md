# Statistical integrity

## Unit of analysis

Many windows from one session do not become many independent sessions.

Distinguish when relevant:
- observations/windows;
- sessions;
- subjects;
- rooms/devices.

Show both lower-level observation counts and effective independent-unit counts when they differ. Make intervals, resampling, and statistical annotations respect the dependence structure relevant to the claim.

## Aggregation

Before plotting an aggregate, know:
- aggregation level;
- statistic;
- denominator;
- missing-data rule.

Do not average percentages blindly when denominators differ materially.

Check whether aggregation changes the claim from individuals/sessions/sites to groups. A group mean or percentage supports a group-level comparison; it does not automatically support a lower-level claim.

When lower-level observation counts differ across independent units or periods, summarize within independent unit × period before cross-unit aggregation unless a justified model explicitly represents the observation process. Do not let units with more rows receive accidental extra weight.

For normalized shares or rates, expose the denominator. Show absolute counts as well when workload, impact, or group size is decision-relevant.

## Uncertainty

Show uncertainty when inference depends on it. A complete raw display of all supported independent units may expose the needed variation without an additional interval; an aggregate trajectory or population claim normally needs an uncertainty treatment aligned with those units.

Options:
- confidence/bootstrap interval;
- IQR;
- raw observations;
- distribution;
- variation across sessions/subjects.

Do not add decorative error bars with unknown meaning.

Name what an interval represents and the independent unit used to compute it. Do not compute row-level intervals when rows are clustered but the claim concerns subjects, sessions, or sites.

## Axes

### Bars
Start from zero when encoding absolute magnitude. For deviations, use the meaningful reference baseline explicitly.

### Lines
Non-zero limits can be appropriate for variation but must be explicit and not selected to manufacture drama.

### Log
Use when multiplicative structure or extreme dynamic range justifies it. Label the transformation and interpret ratios rather than raw differences.

For zero or non-positive values, choose deliberately:

- pair a positive log-scale view with an aligned zero/non-positive indicator or count;
- use a symmetric-log scale only with a defensible linear threshold and disclose that ratio interpretation changes near zero;
- use an offset transform such as `log1p` only when the offset has domain meaning, and label the transform;
- use an untransformed or split view when none of those choices is defensible.

Do not silently drop values or add an arbitrary constant.

## Time

- sort timestamps;
- verify timezone;
- show gaps;
- match tick density to temporal resolution;
- preserve proportional spacing when elapsed intervals differ.

Derive expected gaps from the documented collection schedule or a stated gap rule. Insert line breaks or explicit gap marks without moving observed timestamps. Do not regularize irregular sampling visually unless resampling/interpolation is part of the analysis and is disclosed. Distinguish “zero observed” from “no observation.”

## Small multiples

Use common y scales when comparing magnitude.

Free scales are allowed for shape comparison, but disclose this.

## Transformations

Make normalization, standardization, smoothing, clipping, winsorization, baseline subtraction, or log/dB conversion clear.

## Statistical annotations

Where an annotation carries an inferential claim, state enough to interpret it:

- effect or comparison;
- interval or uncertainty meaning where material;
- test/model and multiplicity treatment when relevant;
- independent unit and sample support.

Do not use significance stars as the only statistical explanation. Do not annotate a test whose independence assumptions conflict with the plotted data structure.

See the [research foundations](../../../RESEARCH_FOUNDATIONS.md#statistical-integrity-in-charts) for supporting evidence and limitations.
