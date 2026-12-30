"""Reusable SVG XML primitives and accessible color palette."""

from __future__ import annotations

import html

PALETTE = {
    "bg": "#FFFFFF",
    "surface": "#F8FAFC",
    "border": "#E2E8F0",
    "text": "#0F172A",
    "muted": "#64748B",
    "grid": "#E2E8F0",
    "primary": "#2563EB",
    "secondary": "#0D9488",
    "accent": "#7C3AED",
    "amber": "#D97706",
    "danger": "#DC2626",
    "success": "#16A34A",
}

GRADE_COLORS = {
    "A+": "#15803D",
    "A": "#2563EB",
    "B": "#0D9488",
    "C": "#D97706",
    "D": "#EA580C",
    "F": "#DC2626",
    "AB": "#64748B",
}


def esc(text: object) -> str:
    return html.escape(str(text), quote=True)


def svg_wrap(width: int, height: int, title: str, body: list[str]) -> str:
    """Wrap SVG element strings inside a responsive accessible SVG root."""
    header = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{esc(title)}">',
        f'  <title>{esc(title)}</title>',
        "  <style>",
        "    text { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif; }",
        "    .title { font-size: 16px; font-weight: 700; fill: #0F172A; }",
        "    .subtitle { font-size: 12px; fill: #64748B; }",
        "    .label { font-size: 12px; fill: #334155; font-weight: 500; }",
        "    .value { font-size: 11px; fill: #0F172A; font-weight: 600; }",
        "    .axis { font-size: 11px; fill: #64748B; }",
        "  </style>",
        f'  <rect x="0" y="0" width="{width}" height="{height}" rx="12" fill="{PALETTE["bg"]}" stroke="{PALETTE["border"]}"/>',
    ]
    return "\n".join(header + body + ["</svg>\n"])
