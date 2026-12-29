"""Applies the palette to widgets, and again when the system switches between
light and dark mode while the app is open."""

from __future__ import annotations

import wx

from tax_easy.ui import palette


def is_dark() -> bool:
    return wx.SystemSettings.GetAppearance().IsDark()


def background(window: wx.Window) -> wx.Colour:
    red, green, blue, alpha = window.GetBackgroundColour().Get(True)
    reported = (red, green, blue) if alpha else None
    return wx.Colour(*palette.background(reported, is_dark()))


def card_colours(parent: wx.Window) -> tuple[wx.Colour, wx.Colour]:
    fill, border = palette.card(background(parent).Get(False), is_dark())
    return wx.Colour(*fill), wx.Colour(*border)


def mute(label: wx.StaticText) -> None:
    """Give a label the muted text colour, now and after a mode switch."""
    label.apply_theme = lambda: label.SetForegroundColour(wx.Colour(*palette.muted_text(is_dark())))
    label.apply_theme()


def apply_to(window: wx.Window) -> None:
    """Re-colour a window and everything in it. Parents go first, because
    children take their background from them."""
    apply = getattr(window, "apply_theme", None)
    if apply is not None:
        apply()
    for child in window.GetChildren():
        apply_to(child)
    window.Refresh()
