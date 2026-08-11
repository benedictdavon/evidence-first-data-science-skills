---
name: explanatory-data-visualization
description: Use this skill only after analysis has already established a defensible finding and the goal is to communicate it in a presentation, stakeholder update, executive summary, one-pager, or communication-focused report. Build one primary visual argument, use concise takeaway/action titles when appropriate, separate slide titles from chart titles, emphasize focus versus context, simplify selectively, align annotations with evidence, preserve caveats, and require truthfulness plus render-inspect-revise QA.
---

# Explanatory Data Visualization

Objective:

> Make an established, defensible finding immediately understandable to the intended audience.

Do not use this skill to discover the finding.

## 1. Hard precondition

Establish before design:

```text
Finding:
Numerical evidence:
Scope/denominator:
Uncertainty/caveat:
Audience:
Medium:
Decision/understanding supported:
```

If the finding remains uncertain, return to analytical visualization.

## 2. One figure, one primary argument

Write:

```text
Audience:
Context:
Takeaway:
Supporting evidence:
What should be noticed first:
What can be removed:
Required caveat:
Medium: slide | standalone figure | one-pager/report
```

Read [the communication brief](references/communication-brief.md).

If two findings require different comparisons, prefer two figures.

## 3. Title hierarchy depends on medium

### Figure embedded in a slide

- slide title = takeaway/action statement;
- chart title = descriptive or omitted.

Example:

Slide title:
`The D40 motion threshold does not transfer to D42`

Chart title:
`Sleeping seconds above the D40 motion threshold`

Do not duplicate the same giant takeaway inside the chart.

### Standalone explanatory figure

The chart title may carry the takeaway, but keep it concise, sentence case, and normally one line.

Read [titles, text, and annotations](references/title-text-annotation.md).

## 4. Build focus from context

Start neutral.

Assign:
- context → gray/muted;
- comparison/reference → restrained secondary treatment;
- focus → one accent or strongest contrast.

Do not highlight everything.

The title, annotation, and visual emphasis must point to the same evidence.

Read [focus versus context](references/focus-context.md).

## 5. Remove what does not serve the argument

After the first design, challenge:
- legend;
- gridline;
- border/spine;
- decimal;
- subtitle;
- repeated data label;
- secondary series;
- redundant annotation;
- footnote already explained elsewhere.

Remove an element only if the evidence remains clear and truthful.

Minimalism is not the objective; signal-to-noise is.

## 6. Annotation is narrative guidance

Use annotations to:
- explain the highlighted exception;
- connect a threshold to consequence;
- identify a before/after event;
- quantify the key comparison;
- place caveats near evidence they limit.

Do not label every value unless exact values are part of the communication task.

## 7. Preserve evidence and caveats

Simplification must not:
- alter denominators;
- hide inconvenient groups;
- truncate scales deceptively;
- remove uncertainty that changes the conclusion;
- turn correlation into causation;
- replace scoped findings with universal claims;
- generalize beyond the tested subject/session/room/device.

Run the [truthfulness gate](references/truthfulness.md).

## 8. Medium-aware layout

### Slides
- larger text than notebook figures;
- fewer competing elements;
- purposeful margins;
- labels readable when projected;
- no duplicate slide/chart headline.

### Standalone report/one-pager
- enough context to survive without spoken narration;
- scope/source notes where needed;
- smaller typography than projection slides;
- self-contained axes/units.

Read [presentation layout](references/presentation-layout.md).

## 9. Mandatory render → inspect → revise

1. Render.
2. Inspect at actual use size.
3. Perform the 5-second attention test.
4. Check title/visual/annotation alignment.
5. Check truthfulness and caveat visibility.
6. Revise and rerender.
7. Stop only when communication QA passes.

Read [visual QA](references/visual-qa.md).

If rendered-image inspection is unavailable, say final visual QA is incomplete.

## 10. Output contract

When converting an analytical chart:
1. preserve evidence;
2. state the supported takeaway;
3. identify what is de-emphasized/removed;
4. produce runnable code;
5. render and inspect when possible;
6. retain caveats needed for accuracy.

Read [explanatory patterns](examples/patterns.md).
