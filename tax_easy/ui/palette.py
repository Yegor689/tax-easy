"""Which colours to use in light and dark mode. Plain (r, g, b) tuples and no
wx import, so the choices can be tested without a display."""

from __future__ import annotations

RGB = tuple[int, int, int]

LIGHT_BACKGROUND: RGB = (236, 236, 236)
DARK_BACKGROUND: RGB = (38, 38, 38)


def _shift(colour: RGB, amount: int) -> RGB:
    return tuple(min(255, max(0, part + amount)) for part in colour)


def background(reported: RGB | None, dark: bool) -> RGB:
    """The background to work from: the one the window reports, unless there is
    none (it is transparent) or it contradicts the system's mode. On macOS 15,
    wx reports transparent black for ordinary panels even in light mode, which
    once gave black cards with black text."""
    if reported is not None and (sum(reported) / 3 < 128) == dark:
        return reported
    return DARK_BACKGROUND if dark else LIGHT_BACKGROUND


def card(base: RGB, dark: bool) -> tuple[RGB, RGB]:
    """A card's fill and border: slightly off the background, so it stands out."""
    if dark:
        return _shift(base, 14), _shift(base, 46)
    return _shift(base, -6), _shift(base, -32)


def muted_text(dark: bool) -> RGB:
    """Hints and labels that should stay behind the numbers, but readable."""
    return (165, 165, 165) if dark else (95, 95, 95)
