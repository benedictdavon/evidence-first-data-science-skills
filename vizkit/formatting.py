"""Small explicit formatting helpers; no chart/story decisions are encoded here."""

from __future__ import annotations

from matplotlib.ticker import PercentFormatter
from .colors import COLORS


def style_axis(ax, *, grid_axis="y", despine=("top", "right"), grid=True):
    for side in despine:
        ax.spines[side].set_visible(False)
    ax.set_axisbelow(True)
    if grid:
        ax.grid(
            axis=grid_axis,
            color=COLORS["grid"],
            linewidth=0.8,
            alpha=1.0,
        )
    return ax


def format_percent_axis(ax, *, axis="y", xmax=1.0, decimals=0):
    formatter = PercentFormatter(xmax=xmax, decimals=decimals)
    target = ax.yaxis if axis == "y" else ax.xaxis
    target.set_major_formatter(formatter)
    return ax


def add_reference_line(
    ax,
    value,
    *,
    axis="x",
    label=None,
    color=None,
    linewidth=1.2,
    linestyle="--",
    alpha=0.95,
):
    color = color or COLORS["muted_text"]

    if axis == "x":
        artist = ax.axvline(
            value, color=color, linewidth=linewidth,
            linestyle=linestyle, alpha=alpha
        )
        if label:
            ax.annotate(
                label,
                xy=(value, 1),
                xycoords=("data", "axes fraction"),
                xytext=(4, -4),
                textcoords="offset points",
                ha="left",
                va="top",
                color=color,
            )
    elif axis == "y":
        artist = ax.axhline(
            value, color=color, linewidth=linewidth,
            linestyle=linestyle, alpha=alpha
        )
        if label:
            ax.annotate(
                label,
                xy=(1, value),
                xycoords=("axes fraction", "data"),
                xytext=(-4, 4),
                textcoords="offset points",
                ha="right",
                va="bottom",
                color=color,
            )
    else:
        raise ValueError("axis must be 'x' or 'y'")

    return artist


def add_zero_line(ax, *, axis="x", **kwargs):
    return add_reference_line(ax, 0, axis=axis, **kwargs)
