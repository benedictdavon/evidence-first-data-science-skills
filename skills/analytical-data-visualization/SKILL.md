---
name: analytical-data-visualization
description: Use this skill when creating or improving charts whose purpose is to inspect, compare, diagnose, or verify evidence, including EDA, experiments, model evaluation, time series, repeated measures, scientific figures, and technical reports. Choose encodings by analytical task, preserve denominators, dependence, uncertainty, and missing periods, and inspect the rendered result. Do not force a takeaway headline or use this skill for a stakeholder chart whose supported message is already established.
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
Which comparison must be easiest to inspect:
Representation: raw | aggregated | model-derived
Expected sampling schedule / missingness meaning:
Transform and interpretation:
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
- dual axes when a shared scale, indexing, aligned panels, or small multiples answer the question more clearly;
- 3D;
- rainbow palettes;
- decorative gradients;
- novelty that reduces analytical precision.

## 3. Preserve statistical integrity

Before styling, verify:
- correct unit of analysis;
- independent-unit and lower-level sample counts are distinguished;
- no hidden aggregation changing the question;
- paired/repeated observations remain identifiable when pairing matters;
- uncertainty shown for aggregate or population claims when it affects interpretation; a complete raw display may instead expose the relevant variation directly;
- sample/group imbalance disclosed when material;
- colour, ordering or labels that classify groups (above/below a reference, "problem" vs "fine") follow the interval or a stated test, not the point estimate; mark low-support groups as inconclusive rather than highlighting them;
- temporal gaps not silently connected;
- common scales across panels when magnitude comparison is intended;
- bars use a meaningful zero/reference;
- non-zero line baselines are explicit;
- smoothing/normalization/transforms are stated and interpretable;
- log scales handle zero and non-positive values explicitly;
- normalized views do not conceal decision-relevant absolute counts.

Read [statistical integrity](references/statistical-integrity.md) when aggregation, uncertainty, transformed scales, or small samples matter.

## 4. Use restrained hierarchy

Default attention order:
1. data / intended comparison;
2. essential labels and references;
3. supporting context.

The data should normally be visually stronger than the title, grid, legend, or footnote.

### Title policy

Prefer short descriptive titles:
- `Response time by service tier`
- `Calibration by predicted-risk group`
- `Daily volume and missing collection periods`

Use a descriptive or question-oriented title by default. Do not force an unverified conclusion into a prose headline; put interpretation in adjacent text or a caption unless the task is explicitly explanatory.

When the finding is already established and the purpose is stakeholder communication, route to `explanatory-data-visualization`.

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
- verify contrast and redundant cues at final output size.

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

## 9. Render → inspect → revise produced figures

A non-trivial produced figure is not finished from code inspection.

1. Render.
2. Inspect at intended display size by opening the rendered image file itself (for example, read the PNG with your file or image viewer). A successful `savefig` or clean code run is not inspection.
3. Diagnose typography, clipping, overlap, whitespace, alignment, density, color hierarchy, and readability.
4. Revise code.
5. Render again.
6. Stop only when QA passes.

Read [visual QA](references/visual-qa.md).

If rendered-image inspection is unavailable, say that final visual QA is incomplete instead of claiming the chart is polished.

For a design recommendation without figure production, provide the intended-size QA plan rather than claiming that render QA occurred.

## 10. Output contract

When asked to make or improve a figure:
1. preserve data/analysis semantics;
2. produce runnable code;
3. render when the environment permits;
4. inspect and revise, then tell the user in one or two lines what you checked in the render and what you changed (for example: "Opened figures/x.png at saved size: gap shaded, labels unclipped, legend clear of data"); if you could not view the image, say that visual QA is incomplete;
5. summarize what can be read from the figure and any material caveat;
6. recommend a table or numeric summary instead when a chart would add no useful comparison.

When asked only for a design recommendation, specify the chart semantics and QA plan; produce code or a render only if implementation is requested.

Read [analytical patterns](examples/patterns.md) for common analytical patterns.
