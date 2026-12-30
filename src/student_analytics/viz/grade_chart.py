"""SVG vertical bar chart generator for student grade distribution."""

from __future__ import annotations

from collections.abc import Mapping

from student_analytics.config.constants import VALID_GRADES
from student_analytics.viz.primitives import GRADE_COLORS, PALETTE, esc, svg_wrap


def render_grade_distribution_svg(grade_counts: Mapping[str, int]) -> str:
    """Render vertical bar chart showing student count per grade band."""
    width, height = 720, 340
    margin_l, margin_r, margin_t, margin_b = 56, 36, 72, 52
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    grades = [g for g in VALID_GRADES if g in grade_counts] or list(grade_counts.keys())
    max_val = max(grade_counts.values(), default=1) or 1
    slot_w = plot_w / max(len(grades), 1)
    bar_w = min(56.0, slot_w * 0.62)

    body = [
        '  <text x="28" y="34" class="title">Student Grade Distribution</text>',
        '  <text x="28" y="54" class="subtitle">Count of students per grade band (AB tracked separately from F)</text>',
    ]
    for step in range(5):
        y = margin_t + plot_h - (step / 4.0) * plot_h
        tick_val = round(max_val * (step / 4.0))
        body.append(f'  <line x1="{margin_l}" y1="{y:.1f}" x2="{width - margin_r}" y2="{y:.1f}" stroke="{PALETTE["grid"]}" stroke-dasharray="3,3"/>')
        body.append(f'  <text x="{margin_l - 10}" y="{y + 4:.1f}" text-anchor="end" class="axis">{tick_val}</text>')

    for idx, g in enumerate(grades):
        cnt = grade_counts.get(g, 0)
        bar_h = (cnt / max_val) * plot_h
        x = margin_l + idx * slot_w + (slot_w - bar_w) / 2.0
        y = margin_t + plot_h - bar_h
        color = GRADE_COLORS.get(g, PALETTE["primary"])
        body.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" rx="6" fill="{color}"/>')
        body.append(f'  <text x="{x + bar_w / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle" class="value">{cnt}</text>')
        body.append(f'  <text x="{x + bar_w / 2:.1f}" y="{margin_t + plot_h + 22}" text-anchor="middle" class="label">{esc(g)}</text>')
    return svg_wrap(width, height, "Student Grade Distribution", body)
