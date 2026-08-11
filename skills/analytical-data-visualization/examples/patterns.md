# Analytical patterns

## Repeated before-and-after measurements

Question: did the measured outcome change within participants?

Use connected observations when the number of participants remains readable, or plot the distribution of within-participant differences. Show participant `n`; do not replace the paired structure with two independent bars and unrelated error bars.

## Imbalanced classifier diagnostics

Question: how does the classifier behave at the intended operating point and across environments?

Combine decision-relevant views rather than relying on pooled accuracy:

- precision-recall or another prevalence-aware ranking view when rare positives matter;
- confusion counts/rates at the selected threshold;
- calibration when probability quality matters;
- performance and support by site, session, device, or time period.

Label prevalence, denominator, threshold, and interval meaning.

## Irregular time series with a collection gap

Question: what changed over time, and where is evidence absent?

Preserve proportional elapsed-time spacing. Break the line or mark the collection gap; do not connect the last pre-gap value directly to the first post-gap value. Distinguish missing observations from observed zeros and disclose any resampling or interpolation.

## Normalized and absolute comparisons

Question: did composition change, and what was the operational volume?

A 100% stacked bar can show composition, but it can conceal large denominator differences. Pair it with total counts, aligned absolute bars, or clear denominator labels when volume affects interpretation.

## Dense sensing sessions

For many sessions and several measurements, use small multiples with shared scales where magnitude comparison is intended, shared figure-level labels, deliberate temporal ticks, and enough panel height to inspect trajectories. Retain one sensing example as a pattern, not as the assumed domain of the skill.
