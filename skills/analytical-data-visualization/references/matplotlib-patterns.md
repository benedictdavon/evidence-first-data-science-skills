# Matplotlib patterns

## Object-oriented API

```python
fig, ax = plt.subplots(figsize=(8, 4.8), dpi=130)
ax.plot(...)
ax.set(...)
```

Prefer this over mutable pyplot state in complex figures.

## Style context

```python
with plt.style.context(["path/to/base.mplstyle", "path/to/analytical.mplstyle"]):
    fig, ax = plt.subplots(...)
```

Use temporary contexts to avoid surprising later notebook cells.

## Axis cleanup

```python
ax.spines[["top", "right"]].set_visible(False)
ax.grid(axis="y", color="#E4E8EB", linewidth=0.8)
ax.set_axisbelow(True)
```

Do not automatically grid both axes.

## Horizontal comparison

```python
order = np.argsort(values)
y = np.arange(len(labels))

fig, ax = plt.subplots(
    figsize=(8, max(3.2, 0.42 * len(labels) + 1.4)),
    dpi=130,
)
ax.barh(y, np.asarray(values)[order], color="#3B7897", height=0.66)
ax.set_yticks(y, np.asarray(labels)[order])
ax.spines[["top", "right", "left"]].set_visible(False)
ax.grid(axis="x", color="#E4E8EB", linewidth=0.8)
ax.set_axisbelow(True)
fig.tight_layout()
```

## Small multiples

```python
fig, axes = plt.subplots(
    nrows=n_rows,
    ncols=n_cols,
    sharex="col",
    sharey="col",
    figsize=(12, 2.2 * n_rows + 1.2),
    constrained_layout=True,
)

fig.supxlabel("Round start, Taiwan time (UTC+8)")
fig.supylabel("Raw |CSI|")
```

Do not repeat identical axis-title text inside every panel.

## Dates

Use date locators/formatters rather than hand-built dense timestamps.

## Complex geometry

Use `GridSpec` or subfigures for:
- unequal panel widths;
- shared colorbar;
- dedicated annotation area;
- independently controlled title/legend regions.

Do not fix structural problems with extreme `bbox_to_anchor` offsets.

## Reuse

When the same formatting repeats across notebooks, move it into a project module. The optional `vizkit/` included with this bundle is one small starter implementation.
