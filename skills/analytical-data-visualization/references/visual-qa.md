# Analytical visual QA

Inspect the actual render at intended size.

## Purpose
- Is the analytical question quickly apparent?
- Is the intended comparison easy?
- Is the data/comparison the strongest visual object?

## Typography
- Title proportionate?
- Ticks readable?
- Unnecessary bold?
- Units clear?
- Hierarchy obvious?

## Geometry
- Clipping/overlap?
- Weird gaps?
- Excess blank canvas?
- Misaligned panels?
- Bars too thick/thin?
- Labels too far from marks?
- Legend disproportionate?

## Density
- Too many ticks?
- Too many annotations?
- Too many panels?
- Repeated information in every panel?

## Color
- Does color encode meaning?
- Is context sufficiently subdued?
- Is the plot interpretable without hue alone?

## Statistical reading
- Correct comparable scales?
- Missing periods visible?
- Denominator and independent `n` visible when material?
- Pairing/clustering preserved?
- Uncertainty and statistical annotations defined?
- Normalized values supported by absolute context when needed?
- Log or other transforms interpretable?
- Axis choice non-deceptive?

## Redundancy
Check whether the same statement appears in:
- title;
- subtitle;
- legend;
- annotation;
- axis label;
- footnote.

Remove repetition that does not improve self-containment.

## Iterate
If any important check fails:
1. diagnose;
2. edit;
3. rerender;
4. inspect again.
