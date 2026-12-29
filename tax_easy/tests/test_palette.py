"""Text on the cards must be readable in both modes, whatever wx reports."""

from __future__ import annotations

import pytest

from tax_easy.ui import palette

BLACK, WHITE = (0, 0, 0), (255, 255, 255)


def contrast(a, b) -> float:
    """WCAG contrast ratio: 1 is invisible, 4.5 is the minimum for normal text."""

    def luminance(colour):
        parts = [c / 255 for c in colour]
        parts = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in parts]
        return 0.2126 * parts[0] + 0.7152 * parts[1] + 0.0722 * parts[2]

    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


# (reported background, dark mode). None is a transparent one, as on macOS 15.
CASES = [
    (None, False), (None, True),
    (BLACK, False), ((231, 231, 231), False), (WHITE, False),
    (BLACK, True), ((38, 38, 38), True), (WHITE, True),
]


@pytest.mark.parametrize("reported, dark", CASES)
def test_text_on_cards_is_readable(reported, dark):
    fill, border = palette.card(palette.background(reported, dark), dark)
    assert contrast(WHITE if dark else BLACK, fill) >= 7
    assert contrast(palette.muted_text(dark), fill) >= 4.5
    assert border != fill


def test_a_plausible_background_is_kept():
    assert palette.background((231, 231, 231), False) == (231, 231, 231)
    assert palette.background((38, 38, 38), True) == (38, 38, 38)
