"""Optional vendor-neutral Matplotlib helpers for the bundled visualization skills."""

from .colors import COLORS, QUALITATIVE
from .style import available_modes, style_context, style_paths
from .formatting import (
    style_axis,
    format_percent_axis,
    add_reference_line,
    add_zero_line,
)

__all__ = [
    "COLORS",
    "QUALITATIVE",
    "available_modes",
    "style_context",
    "style_paths",
    "style_axis",
    "format_percent_axis",
    "add_reference_line",
    "add_zero_line",
]
