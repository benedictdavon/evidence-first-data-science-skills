# vizkit

Optional Matplotlib styles and formatting helpers.

The package provides:
- role-based colors;
- composable style sheets;
- low-level formatting.

It does not determine:
- chart type;
- supported finding;
- analytical vs takeaway title;
- whether an annotation or legend is semantically required.

Those decisions remain part of the visualization workflow.

## Example

```python
import matplotlib.pyplot as plt
from vizkit import COLORS, style_axis, style_context

with style_context("analytical"):
    fig, ax = plt.subplots(figsize=(7.5, 4.5))
    ax.bar(["A", "B", "C"], [2.1, 3.4, 2.8], color=COLORS["primary"])
    ax.set_title("Metric by session")
    ax.set_ylabel("Metric (unit)")
    style_axis(ax, grid_axis="y")
    fig.tight_layout()
```

The presentation style changes sizing only:

```python
with style_context("presentation"):
    ...
```

For charts embedded in slides, keep the takeaway in the slide title and avoid duplicating it as an oversized chart title.
