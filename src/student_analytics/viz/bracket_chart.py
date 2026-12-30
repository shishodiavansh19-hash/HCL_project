"""SVG bar chart comparing mean marks across attendance brackets."""

from __future__ import annotations

from collections.abc import Sequence

from student_analytics.models.department_kpi import AttendanceBracketStats
from student_analytics.viz.primitives import PALETTE, esc, svg_wrap


def render_attendance_brackets_svg(brackets: Sequence[AttendanceBracketStats]) -> str:
    """Render vertical bar chart showing average marks for each attendance bracket."""
    width, height = 720, 340
    margin_l, margin_r, margin_t, margin_b = 60, 36, 72, 62
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b
    slot_w = plot_w / max(len(brackets), 1)
    bar_w = min(84.0, slot_w * 0.56)
    colors = (PALETTE["danger"], PALETTE["amber"], PALETTE["secondary"], PALETTE["primary"])

    body = [
        '  <text x="28" y="34" class="title">Average Marks by Attendance Bracket</text>',
        '  <text x="28" y="54" class="subtitle">Shows strong link between classroom attendance and academic outcomes</text>',
    ]
    for tick in (0, 25, 50, 75, 100):
        y = margin_t + plot_h - (tick / 100.0) * plot_h
        body.append(f'  <line x1="{margin_l}" y1="{y:.1f}" x2="{width - margin_r}" y2="{y:.1f}" stroke="{PALETTE["grid"]}" stroke-dasharray="3,3"/>')
        body.append(f'  <text x="{margin_l - 10}" y="{y + 4:.1f}" text-anchor="end" class="axis">{tick}%</text>')

    for idx, b in enumerate(brackets):
        val = b.mean_marks or 0.0
        bar_h = (val / 100.0) * plot_h
        x = margin_l + idx * slot_w + (slot_w - bar_w) / 2.0
        y = margin_t + plot_h - bar_h
        color = colors[idx % len(colors)]
        body.append(f'  <rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" rx="6" fill="{color}"/>')
        body.append(f'  <text x="{x + bar_w / 2:.1f}" y="{y - 6:.1f}" text-anchor="middle" class="value">{val:.1f}% (n={b.student_count})</text>')
        body.append(f'  <text x="{x + bar_w / 2:.1f}" y="{margin_t + plot_h + 22}" text-anchor="middle" class="label">{esc(b.label)}</text>')
        pr = f"Pass {b.pass_rate:.0f}%" if b.pass_rate is not None else "No data"
        body.append(f'  <text x="{x + bar_w / 2:.1f}" y="{margin_t + plot_h + 40}" text-anchor="middle" class="axis">{pr}</text>')
    return svg_wrap(width, height, "Average Marks by Attendance Bracket", body)
