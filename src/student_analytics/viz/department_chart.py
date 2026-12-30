"""SVG horizontal bar chart generator for department mean percentages."""

from __future__ import annotations

from collections.abc import Sequence

from student_analytics.config.catalog import department_color
from student_analytics.models.stats import DepartmentStats
from student_analytics.viz.primitives import PALETTE, esc, svg_wrap


def render_department_bar_svg(depts: Sequence[DepartmentStats]) -> str:
    """Render clean horizontal bar chart of department mean percentage & pass rate."""
    width, height = 720, 320
    margin_l, margin_r, margin_t = 120, 120, 72
    plot_w = width - margin_l - margin_r
    row_h = 52

    body = [
        '  <text x="28" y="34" class="title">Department Mean Performance &amp; Pass Rate</text>',
        '  <text x="28" y="54" class="subtitle">Student-grain averages excluding fully absent (AB) records</text>',
    ]
    for tick in (0, 25, 50, 75, 100):
        x = margin_l + (tick / 100.0) * plot_w
        body.append(f'  <line x1="{x:.1f}" y1="{margin_t}" x2="{x:.1f}" y2="{margin_t + len(depts) * row_h}" stroke="{PALETTE["grid"]}" stroke-dasharray="3,3"/>')
        body.append(f'  <text x="{x:.1f}" y="{margin_t + len(depts) * row_h + 18}" text-anchor="middle" class="axis">{tick}%</text>')

    for idx, d in enumerate(depts):
        y = margin_t + idx * row_h + 10
        val = d.mean_percentage or 0.0
        bar_w = (val / 100.0) * plot_w
        color = department_color(d.department)
        body.append(f'  <text x="{margin_l - 12}" y="{y + 20}" text-anchor="end" class="label">{esc(d.department)} ({d.student_count})</text>')
        body.append(f'  <rect x="{margin_l}" y="{y}" width="{plot_w}" height="28" rx="6" fill="#F1F5F9"/>')
        body.append(f'  <rect x="{margin_l}" y="{y}" width="{bar_w:.1f}" height="28" rx="6" fill="{color}"/>')
        pr = f"{d.pass_rate:.1f}%" if d.pass_rate is not None else "N/A"
        body.append(f'  <text x="{margin_l + plot_w + 10}" y="{y + 18}" class="value">{val:.1f}% | Pass {pr}</text>')
    return svg_wrap(width, height, "Department Mean Performance and Pass Rate", body)
