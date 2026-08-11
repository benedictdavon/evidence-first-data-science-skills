---
name: analytical-data-visualization
description: Use this skill when creating or improving charts for EDA, experiments, engineering diagnostics, model evaluation, time series, sensing data, ablations, scientific/thesis/paper figures, or technical reports where the purpose is to inspect, compare, or verify evidence. Choose charts by analytical task, preserve statistical integrity, use restrained typography/color, handle small multiples deliberately, and require render-inspect-revise visual QA. Prefer descriptive titles over takeaway headlines.
---

# Analytical Data Visualization

Objective:

> Make evidence easy to inspect, compare, and verify.

Do not optimize for generic infographic styling.

## 1. Build a plot brief before code

For each non-trivial figure:

```text
Question:
Unit of analysis:
Primary comparison:
Secondary context:
Chart task:
Required precision:
Uncertainty / sample size:
Intended output: notebook | technical report | paper/thesis
What should the eye notice first:
```

If chart choice is non-obvious, read [chart selection](references/chart-selection.md).

## 2. Choose encoding from the analytical task

Prefer the simplest encoding that supports the intended comparison.

Priorities:
- position/length for precise quantitative comparison;
- line for ordered time;
- small multiples when many repeated groups make overlays hard to inspect;
- deviation plots when a meaningful reference exists;
- distribution plots when within-group variation matters;
- scatter/hexbin for numeric relationships;
- composition charts only when part-to-whole is actually the question.

Avoid:
- dual axes unless unavoidable and explicitly justified;
- 3D;
- rainbow palettes;
- decorative gradients;
- novelty that reduces analytical precision.

## 3. Preserve statistical integrity

Before styling, verify:
- correct unit of analysis;
- no hidden aggregation changing the question;
- uncertainty shown when material;
- sample/group imbalance disclosed when material;
- temporal gaps not silently connected;
- common scales across panels when magnitude comparison is intended;
- bars use a meaningful zero/reference;
- non-zero line baselines are explicit;
- smoothing/normalization/transforms are stated.

Read [statistical integrity](references/statistical-integrity.md) when aggregation, uncertainty, transformed scales, or small samples matter.

## 4. Use restrained hierarchy

Default attention order:
1. data / intended comparison;
2. essential labels and references;
3. supporting context.

The data should normally be visually stronger than the title, grid, legend, or footnote.

### Title policy

Prefer short descriptive titles:
- `Raw CSI level relative to D40`
- `Sleep-epoch rejection by detection gate`
- `Raw CSI statistics across sessions`

Do not automatically convert the conclusion into a giant prose title. Put interpretation in adjacent text/caption unless the task is explicitly explanatory.

For typography and whitespace, read [layout and typography](references/layout-typography.md).

## 5. Color has a job

Default:

**neutral/context → semantic color → highlight**

- single series: normally one primary color;
- context/reference: gray/muted;
- categorical hues only when categories need persistent decoding;
- ordered magnitude: sequential scale;
- meaningful midpoint: diverging scale;
- never rely on color alone for an essential distinction.

Read [color and accessibility](references/color-accessibility.md).

## 6. Labels, legends, and annotations

Prefer direct labels when they reduce lookup and do not collide.

Do not keep both a legend and direct labels if they encode exactly the same mapping.

Every annotation must have a job:
- identify an important observation;
- mark a threshold/reference;
- expose an outlier;
- explain an event;
- provide an exact comparison value;
- clarify an unfamiliar encoding.

Remove redundant text, not useful text.

## 7. Small multiples need deliberate geometry

For repeated sessions/groups:
- use common scales when direct comparison is intended;
- place panel identity consistently;
- avoid repeating identical axis titles in every panel;
- suppress repeated tick labels where comparison remains clear;
- thin temporal ticks intentionally;
- preserve inspectable panel size;
- split the figure if one canvas becomes too dense.

Read [small multiples](references/small-multiples.md) before dense faceted time-series work.

## 8. Implementation

For non-trivial Matplotlib:
- use object-oriented APIs;
- use `GridSpec`/subfigures for structural layout;
- derive `figsize` from content;
- prefer reusable project plotting utilities when present;
- use temporary style contexts rather than permanently mutating global defaults;
- treat `tight_layout()` as a finishing aid, not a substitute for geometry design.

Read [Matplotlib patterns](references/matplotlib-patterns.md).

## 9. Mandatory render → inspect → revise

A non-trivial figure is not finished from code inspection.

1. Render.
2. Inspect at intended display size.
3. Diagnose typography, clipping, overlap, whitespace, alignment, density, color hierarchy, and readability.
4. Revise code.
5. Render again.
6. Stop only when QA passes.

Read [visual QA](references/visual-qa.md).

If rendered-image inspection is unavailable, say that final visual QA is incomplete instead of claiming the chart is polished.

## 10. Output contract

When asked to make/improve a figure:
1. preserve data/analysis semantics;
2. produce runnable code;
3. render when the environment permits;
4. inspect and revise;
5. summarize what the figure shows and any material caveat.

Read [analytical patterns](examples/patterns.md) for common analytical patterns.
