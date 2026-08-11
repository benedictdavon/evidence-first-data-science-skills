---
name: explanatory-data-visualization
description: Use this skill when analysis supports a defensible finding and the goal is to communicate it in a presentation, stakeholder update, executive summary, one-pager, report, dashboard, or standalone figure. Also use its truthfulness gate defensively when a user asks to package a claimed finding but contradictory evidence, denominator changes, baseline selection, uncertainty, or causal wording may invalidate the message. Build a clear primary argument while preserving scope and accessibility. Do not use it to discover a finding or to make an unverified claim look persuasive.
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
Material contradictory evidence:
Baseline/reference and why it is appropriate:
Audience:
Medium:
Decision/understanding supported:
```

If the finding remains uncertain, return to analytical visualization. If the requested takeaway requires hiding a material group, changing the denominator, shopping for a favorable baseline/window, suppressing uncertainty, or implying unsupported causality, rewrite the claim or decline that emphasis.

Treat evidence as **material** when it changes the claim's direction, decision-relevant magnitude, scope, uncertainty, or resulting action.

## 2. One explanatory figure, one primary argument

Write:

```text
Audience:
Context:
Takeaway:
Supporting evidence:
What should be noticed first:
What can be removed:
Required caveat:
Medium: slide | standalone figure | one-pager/report | dashboard/export
```

Read [the communication brief](references/communication-brief.md).

If two findings require different comparisons, prefer two figures. “One primary argument” does not permit removing evidence that materially limits that argument.

This rule applies per explanatory figure or communication unit. A monitoring dashboard may support several coordinated questions and should not be forced into one narrative.

## 3. Title hierarchy depends on medium

### Figure embedded in a slide

- slide title = supported takeaway; use action wording only when the decision context supports the action;
- chart title = descriptive or omitted.

Example:

Slide title: `Device B's failure rate is twice the fleet average`

Chart title: `Failure rate by device model`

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
- omit contradictory cases that materially change the takeaway;
- select a post-hoc baseline or time window because it maximizes the effect;
- hide absolute counts when normalized values conceal decision-relevant scale.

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

### Dashboard or exported dashboard view

- preserve filter, date, denominator, and refresh context;
- use descriptive view titles unless a current, validated alert/status with a defined threshold and comparator warrants a takeaway;
- ensure an exported static view remains interpretable without hover or interaction;
- do not force every coordinated view into one slide-like narrative.

Read [presentation layout](references/presentation-layout.md).

## 9. Mandatory render → inspect → revise

1. Render.
2. Inspect at actual use size.
3. Perform a quick attention check at actual use size.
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
4. produce runnable code when implementation is requested and the medium supports it;
5. render and inspect when possible;
6. retain caveats needed for accuracy.

If one sentence or a small table communicates the supported result more clearly than a chart, recommend it.

Read [explanatory patterns](examples/patterns.md).
