"""Composable Matplotlib style contexts."""

from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path

_STYLE_DIR = Path(__file__).resolve().parent / "styles"
_VALID = ("analytical", "paper", "presentation")


def available_modes():
    return _VALID


def style_paths(mode: str = "analytical"):
    if mode not in _VALID:
        raise ValueError(f"Unknown mode {mode!r}; choose from {_VALID}")
    return [
        str(_STYLE_DIR / "base.mplstyle"),
        str(_STYLE_DIR / f"{mode}.mplstyle"),
    ]


@contextmanager
def style_context(mode: str = "analytical"):
    import matplotlib.pyplot as plt
    with plt.style.context(style_paths(mode)):
        yield
