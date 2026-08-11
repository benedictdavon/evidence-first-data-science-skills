# Layout and typography

## Relative hierarchy

The following are optional starting proportions for notebook or technical-report output, not evidence requirements:
- title: `1.20–1.35 × base`;
- subtitle: `0.95–1.05 × base`;
- axis labels: `0.95–1.00 × base`;
- ticks: `0.85–0.95 × base`;
- annotations: `0.85–1.00 × base`;
- notes/source: `0.80–0.90 × base`.

Change them for the medium, density, and available space. Judge at final rendered size; exact ratios are secondary.

Rules:
- sentence case by default;
- one font family;
- reserve bold/semibold for actual hierarchy;
- do not bold every value;
- keep technical titles on one line when feasible;
- wrap intentionally, not because text collided with the canvas.

## Geometry

Derive figure dimensions from:
- category count;
- longest label;
- panel count;
- time tick density;
- annotation length;
- legend/direct-label requirements.

Do not solve cramped plots by blindly making the canvas enormous.

### Bars
- choose coherent bar width and gaps;
- add extra spacing only when it denotes semantic groups.

### Margins
Reserve only space needed for:
- title/subtitle;
- labels;
- ticks;
- outside annotations;
- legend;
- source/caption if the medium needs it.

Large unexplained blank regions are layout failures.

## Grid and spines

- gridlines weaker than data;
- grid only where it helps estimation;
- remove top/right spines only when doing so preserves scale reading;
- retain structural lines if removing them harms scale reading.

## Titles/subtitles

Use a descriptive title.

Use a subtitle only for necessary:
- scope;
- denominator;
- time range;
- transformation;
- comparison definition.

Do not repeat the title in the subtitle/footnote.
