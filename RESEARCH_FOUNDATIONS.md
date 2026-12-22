# Research foundations

This document maps the repository's consequential guidance to standards, official documentation, and primary research. It is an audit trail, not a claim that every design choice has a universal empirical answer.

Evidence labels used below:

- **Standard or official documentation** — a maintained specification, accessibility standard, or product document. Product details were checked on 2026-08-11 and may change.
- **Primary or peer-reviewed research** — an original study, methods paper, or consensus statement.
- **Institutional guidance** — practice guidance from a public statistical or research organization.
- **Repository policy** — a transparent editorial choice adopted for consistency. Treat it as a default, not a scientific law.

## Agent Skills format, triggers, and evaluation

**Adopted conclusion.** Keep each skill's portable contract in `SKILL.md`; make the `name` and `description` valid and specific; put detailed material in directly linked references; and test trigger behavior with explicit, implicit, boundary, and negative prompts.

**Evidence and source quality.** The current [Agent Skills specification](https://agentskills.io/specification) defines `name` and `description` as required frontmatter and documents optional `license`, `compatibility`, `metadata`, and experimental `allowed-tools` fields. Its current [progressive-disclosure guidance](https://agentskills.io/skill-creation/best-practices) recommends concise instructions and focused, directly referenced supporting files. Current [OpenAI skill documentation](https://developers.openai.com/codex/build-skills) describes explicit and implicit invocation and identifies the description as the primary trigger signal. OpenAI's [skill-evaluation guidance](https://developers.openai.com/blog/eval-skills) (2026-01-22) recommends a compact suite containing direct, paraphrased, and negative cases. These are specification and official implementation sources rather than independent empirical studies.

**Conditions and limits.** Frontmatter extensions and discovery directories differ by host. Evaluation prompts detect regressions in expected behavior but do not prove that every model, client, or future version will route identically. Repository validation therefore checks portable structure separately from optional OpenAI metadata.

**Implemented in.** Every `SKILL.md`, every `evals/evals.yaml`, `agents/openai.yaml`, `validate_bundle.py`, and [PORTABILITY.md](PORTABILITY.md).

## Provenance, data quality, and reproducibility

**Adopted conclusion.** Establish the data's origin, unit of observation, schema, missingness, duplicates, impossible values, and transformation history before inferential or modeling work. Preserve raw inputs when feasible, record transformations, and make computational steps reproducible enough to audit.

**Evidence and source quality.** The W3C [PROV overview](https://www.w3.org/TR/prov-overview/) (2013-04-30) supplies a standard model for describing entities, activities, and agents involved in provenance. The peer-reviewed [FAIR principles](https://www.nature.com/articles/sdata201618) (2016) emphasize findability, accessibility, interoperability, and reuse of scholarly data. Huebner et al.'s peer-reviewed [initial data analysis framework](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009819) (2022) treats data cleaning, screening, and reporting as explicit stages before the main analysis. Wilson et al.'s peer-reviewed [good-enough practices for scientific computing](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1005510) (2017) supports organized data, documented workflows, version control, and reproducible project structure.

**Conditions and limits.** FAIR describes stewardship goals, not a guarantee that a dataset is correct or ethically reusable. Full lineage may be unavailable for external or legacy data; record the gap rather than inventing certainty. Privacy, licensing, and contractual constraints can limit preservation or disclosure. Calculating every reported number with code is **repository policy** for traceability. It does not make a figure correct when a source, unit, or method was misread.

**Implemented in.** `data-science-workflow/SKILL.md`, `references/data-quality-and-provenance.md`, and `references/notebook-cell-patterns.md`.

## Evaluation boundaries and model selection

**Adopted conclusion.** Define the independent unit and deployment boundary before splitting. Keep preprocessing, feature selection, resampling, and tuning inside the training boundary. Use grouped or temporal evaluation when rows are dependent by entity, session, site, batch, household, or time. Use nested resampling when the goal is an unbiased estimate after substantial data-driven model or hyperparameter selection, not as a universal requirement.

**Evidence and source quality.** Scikit-learn's maintained [common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) demonstrates inconsistent preprocessing and leakage and recommends pipelines. Cawley and Talbot's peer-reviewed analysis of [selection bias in performance evaluation](https://jmlr.org/papers/v11/cawley10a.html) (2010) shows how model selection can overfit the evaluation criterion. Scikit-learn's [nested versus non-nested cross-validation example](https://scikit-learn.org/stable/auto_examples/model_selection/plot_nested_cross_validation_iris.html) operationalizes that distinction. Its maintained [TimeSeriesSplit documentation](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html) explains why ordinary random folds can train on future observations. Hurlbert's peer-reviewed paper on [pseudoreplication](https://esajournals.onlinelibrary.wiley.com/doi/10.2307/1942661) (1984) establishes the inferential problem created when non-independent observations are treated as replicates.

**Conditions and limits.** Scikit-learn pages are implementation guidance, not universal statistical standards. Exact split design depends on the data-generating process and intended deployment. Nested resampling may be unnecessary for a fixed, prespecified model comparison and can be impractical with extremely small or costly samples; disclose the compromise and narrow the claim.

**Implemented in.** `data-science-workflow/SKILL.md` and `references/split-safety.md`.

## Metrics, thresholds, and calibration

**Adopted conclusion.** Choose metrics from the decision problem, class balance, error costs, and use of predicted probabilities. Treat threshold selection as a separate, training-side decision. Report calibration when probability quality matters. Under strong class imbalance, inspect precision-recall behavior in addition to metrics that can obscure minority-class performance; do not require PR-AUC for every task.

**Evidence and source quality.** Saito and Rehmsmeier's peer-reviewed study of [precision-recall and ROC plots under class imbalance](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0118432) (2015) demonstrates why precision-recall views can be more informative for imbalanced binary outcomes. Scikit-learn's maintained guides on [decision-threshold tuning](https://scikit-learn.org/stable/modules/classification_threshold.html) and [probability calibration](https://scikit-learn.org/stable/modules/calibration.html) distinguish probability estimation, action thresholds, and calibration assessment.

**Conditions and limits.** Metric suitability depends on the estimand and operational decision. Precision-recall curves depend on prevalence, so comparisons across populations need care. Calibration is outcome-, horizon-, and population-specific. Never choose a threshold on the final test set and then report that same set as untouched evidence.

**Implemented in.** `data-science-workflow/SKILL.md` and `references/model-evaluation.md`.

## Uncertainty, multiplicity, and robustness

**Adopted conclusion.** Report effect magnitude and uncertainty rather than treating a single significance threshold as the conclusion. Define the effective independent sample size. Justify sample size from the estimand and intended precision or power instead of applying a fixed minimum. Address missingness and influential observations with a stated mechanism or sensitivity analysis. Control or explicitly scope multiplicity when many claims are screened, and test whether reasonable analytical choices materially change the conclusion.

**Evidence and source quality.** The American Statistical Association's peer-reviewed [statement on p-values](https://pmc.ncbi.nlm.nih.gov/articles/PMC5187603/) (2016) rejects bright-line scientific conclusions based only on a threshold. Lakens' peer-reviewed [sample-size justification](https://online.ucpress.edu/collabra/article/8/1/33267/120491/Sample-Size-Justification) (2022) explains why sample size should follow inferential goals rather than a universal number; Riley et al.'s peer-reviewed [prediction-model sample-size guidance](https://www.bmj.com/content/368/bmj.m441) (2020) gives a domain-specific example. Sterne et al.'s peer-reviewed [missing-data guidance](https://www.bmj.com/content/338/bmj.b2393) (2009) explains why complete-case analysis and imputation require assumptions. NIST's maintained [outlier guidance](https://www.itl.nist.gov/div898/handbook/eda/section3/eda35h.htm) cautions that apparent outliers may be valid observations and should be investigated. Benjamini and Hochberg's peer-reviewed [false-discovery-rate procedure](https://academic.oup.com/jrsssb/article/57/1/289/7035855) (1995) provides one multiplicity-control method. Simonsohn, Simmons, and Nelson's peer-reviewed [specification-curve analysis](https://www.nature.com/articles/s41562-020-0912-z) (2020) formalizes robustness checks across defensible analytical choices.

**Conditions and limits.** No uncertainty interval repairs selection bias, leakage, confounding, or a misspecified estimand. FDR control is one option, not a mandatory answer for all confirmatory designs. Outlier handling, missing-data methods, and robustness specifications must be chosen from domain knowledge and the data-generating process; do not delete observations or enumerate specifications mechanically.

**Implemented in.** `data-science-workflow/SKILL.md`, `references/evidence-uncertainty-and-robustness.md`, and the visualization skills' integrity checks.

## Graphical perception and analytical displays

**Adopted conclusion.** Select a display by the comparison the reader must make and prefer accurately decoded channels such as position on a common scale for precise comparisons. Show distributions or observations when aggregation would hide important structure. Keep analytical titles descriptive until a conclusion has been established.

**Evidence and source quality.** Cleveland and McGill's peer-reviewed [graphical-perception experiments](https://www.jstor.org/stable/2288400) (1984) compare the accuracy of elementary visual encodings. Heer and Bostock's peer-reviewed [crowdsourced replication](https://dl.acm.org/doi/10.1145/1753326.1753357) (2010) reproduces and extends parts of that work at larger scale. Weissgerber et al.'s peer-reviewed [analysis of bar charts for continuous data](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.1002128) (2015) demonstrates how mean-and-error displays can conceal distributional features. The maintained [Financial Times Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/tree/main/visual-vocabulary) is institutional/editorial guidance that organizes charts by analytical relationship.

**Conditions and limits.** Perceptual rankings do not determine the best chart by themselves: task, audience, data density, uncertainty, and medium matter. Showing every observation may be illegible, sensitive, or misleading for very large or dependent data; use summaries, sampling, density views, or aggregation while disclosing the transformation.

**Implemented in.** `analytical-data-visualization/SKILL.md` and `references/chart-selection.md`.

## Statistical integrity in charts

**Adopted conclusion.** Make denominators, aggregation, uncertainty, missingness, effective sample size, and axis transformations visible enough to interpret the chart. Preserve time spacing when interval length matters. Show absolute context alongside normalized views when normalization could change the decision. Review truncated axes and dual axes for distortion; do not impose an absolute ban on either.

**Evidence and source quality.** The analytical basis comes from the uncertainty, pseudoreplication, and distribution sources above. UK public-statistics guidance on [line-chart axes](https://service-manual.ons.gov.uk/data-visualisation/chart-types/line-chart) and broader [chart design](https://analysisfunction.civilservice.gov.uk/policy-store/data-visualisation-charts/) treats axis baselines, labeling, and chart form as contextual design decisions rather than universal prohibitions. These are institutional guidelines, not controlled experiments proving one rule for all charts.

**Conditions and limits.** A zero baseline is usually important for length encodings such as bars but often wasteful for position encodings such as lines. A nonzero baseline must not exaggerate a small change. Dual axes can support a defensible indexed or physically linked comparison, but unrelated scales invite false correlation; prefer aligned panels when practical. Log transforms require positive-domain handling and explicit labels.

**Implemented in.** Both visualization `SKILL.md` files and `analytical-data-visualization/references/statistical-integrity.md`.

## Accessibility and redundant encoding

**Adopted conclusion.** Do not use color as the only signal. Provide sufficient contrast, readable text at final display size, explicit labels or legends, and redundant encodings such as shape, line style, position, or text. Supply an accessible textual equivalent when the delivery medium supports it.

**Evidence and source quality.** [WCAG 2.2](https://www.w3.org/TR/WCAG22/) (W3C Recommendation, 2024-12-12) is an accessibility standard. Its guidance on [use of color](https://www.w3.org/WAI/WCAG21/Understanding/use-of-color.html) requires another visual means when color conveys information. UK government maintained [accessible data-visualization guidance](https://docs.data-community.publishing.service.gov.uk/analysis/best-practice/accessible-data/) translates accessibility principles into chart practice.

**Conditions and limits.** WCAG success criteria apply to web content; static print and projected slides need medium-specific checks. Contrast ratios alone do not ensure that dense charts, small labels, or complex interactions are understandable. Validate the rendered artifact in its actual delivery context.

**Implemented in.** Both visualization `SKILL.md` files, `analytical-data-visualization/references/color-accessibility.md`, and `explanatory-data-visualization/references/presentation-layout.md`.

## Truthful explanatory communication

**Adopted conclusion.** Build explanatory charts only after verifying the finding against the stated baseline, denominator, time window, comparison group, uncertainty, and contradictory evidence. Match causal language to the design. Align title, annotation, and visual emphasis with the same supported evidence, and retain material caveats even when they weaken the story.

**Evidence and source quality.** The [European Code of Conduct for Research Integrity](https://allea.org/code-of-conduct/) (revised 2023) is a consensus code covering reliable design, transparent reporting, and honest communication. NIST's [AI Risk Management Framework 1.0](https://www.nist.gov/itl/ai-risk-management-framework) (2023) is voluntary institutional guidance emphasizing validity, reliability, accountability, transparency, and context of use. Mitchell et al.'s peer-reviewed [model cards](https://dl.acm.org/doi/10.1145/3287560.3287596) (2019) supports documenting intended use, evaluation conditions, performance, and limitations for trained models.

**Conditions and limits.** These sources support transparency and contextualized claims; they do not prescribe a single chart layout. Causal claims additionally require a design and assumptions that identify a causal effect. A visually compelling chart cannot strengthen weak evidence.

**Implemented in.** `explanatory-data-visualization/SKILL.md` and `references/truthfulness.md`.

## Explanatory text, emphasis, and medium

**Adopted conclusion.** Use text and emphasis to direct attention to verified evidence, and adapt their amount and placement to the medium. Use takeaway titles for explanatory communication when the claim is supported; keep analytical titles descriptive. Test a static output at final size and review an interactive dashboard in context rather than assuming one layout transfers across media.

**Evidence and source quality.** Stokes et al.'s peer-reviewed study, [*Striking a Balance*](https://arxiv.org/abs/2208.01780) (2022), finds that reader preferences and takeaways depend on the semantic content and placement of text, not merely its quantity. Xiong et al.'s peer-reviewed study of [bar-chart arrangement](https://dl.acm.org/doi/10.1109/TVCG.2021.3114823) (2022) shows that arrangement affects the comparisons viewers report. These studies support careful alignment, not a universal formula for title length or annotation count.

**Conditions and limits.** Effects can depend on chart type, task, reader, and viewing environment. The repository's quick attention check is an editorial QA heuristic, not a validated diagnostic or a claim that comprehension can be established in five seconds. Dashboard states, filters, hover content, and responsive layouts require checks that a static export cannot cover.

**Implemented in.** `explanatory-data-visualization/SKILL.md`, `references/title-text-annotation.md`, and `references/presentation-layout.md`.

## Repository visualization policies

The following choices are **repository policy**, adopted to create consistent defaults while leaving room for justified exceptions:

- use role-based colors and restrained emphasis rather than a fixed universal palette;
- use direct labels when they remain legible, otherwise use a clear legend;
- remove spines and gridlines only when they do not carry needed scale or reference information;
- treat exact typography ratios and figure dimensions as optional implementation starting points;
- use descriptive titles during analysis and evidence-backed takeaway titles for explanation;
- treat `vizkit` as an optional helper, never as a requirement for following a skill.

These choices are informed by the sources above and by maintained editorial guides such as the [Urban Institute Data Visualization Style Guide](https://urbaninstitute.github.io/graphics-styleguide/), but they should not be cited as universal empirical facts. Matplotlib's official [style-sheet documentation](https://matplotlib.org/stable/users/explain/customizing.html) supports the implementation mechanism used by `vizkit`.

## Deliberately not adopted

The repository does **not** adopt a universal minimum sample size, mandatory nested cross-validation, mandatory mutual-information feature selection, universal PR-AUC reporting, automatic outlier deletion, an absolute dual-axis ban, or takeaway titles for exploratory analysis. Each is either context-dependent, unsupported as a universal rule, or capable of obscuring the actual estimand and data-generating process.

## Remaining evidence gaps

Research does not yet supply universal answers for exact font ratios, annotation counts, dashboard density, legend placement, palette size, or the duration of an attention check. Those decisions remain medium- and audience-dependent repository defaults. New evidence should change a rule only when its population, task, outcome, and limitations match the intended use closely enough to justify the change.
