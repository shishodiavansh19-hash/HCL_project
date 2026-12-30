"""SVG scatter plot generator for attendance % vs overall marks %."""

from __future__ import annotations

from collections.abc import Iterable

from student_analytics.analytics.correlation import linear_regression
from student_analytics.config.catalog import department_color
from student_analytics.models.student import StudentSummary
from student_analytics.viz.primitives import PALETTE, esc, svg_wrap


def render_attendance_vs_marks_svg(students: Iterable[StudentSummary]) -> str:
    """Render scatter plot with 75% attendance threshold and OLS trend line."""
    points = [
        s for s in students
        if s.attendance_percentage is not None and s.overall_percentage is not None
    ]
    width, height = 740, 420
    margin_l, margin_r, margin_t, margin_b = 64, 120, 74, 58
    plot_w = width - margin_l - margin_r
    plot_h = height - margin_t - margin_b

    def sx(att: float) -> float:
        return margin_l + (max(40.0, min(100.0, att)) - 40.0) / 60.0 * plot_w

    def sy(pct: float) -> float:
        return margin_t + plot_h - (max(20.0, min(100.0, pct)) - 20.0) / 80.0 * plot_h

    body = [
        '  <text x="28" y="34" class="title">Attendance Percentage vs Overall Marks</text>',
        '  <text x="28" y="54" class="subtitle">Dashed vertical rule marks the 75% attendance eligibility threshold</text>',
    ]
    for ytick in range(20, 101, 20):
        y = sy(ytick)
        body.append(f'  <line x1="{margin_l}" y1="{y:.1f}" x2="{margin_l + plot_w}" y2="{y:.1f}" stroke="{PALETTE["grid"]}" stroke-dasharray="3,3"/>')
        body.append(f'  <text x="{margin_l - 10}" y="{y + 4:.1f}" text-anchor="end" class="axis">{ytick}%</text>')
    for xtick in range(40, 101, 15):
        x = sx(xtick)
        body.append(f'  <line x1="{x:.1f}" y1="{margin_t}" x2="{x:.1f}" y2="{margin_t + plot_h}" stroke="{PALETTE["grid"]}" stroke-dasharray="3,3"/>')
        body.append(f'  <text x="{x:.1f}" y="{margin_t + plot_h + 20}" text-anchor="middle" class="axis">{xtick}%</text>')

    tx = sx(75.0)
    body.append(f'  <line x1="{tx:.1f}" y1="{margin_t}" x2="{tx:.1f}" y2="{margin_t + plot_h}" stroke="{PALETTE["danger"]}" stroke-width="1.5" stroke-dasharray="6,4"/>')
    body.append(f'  <text x="{tx - 4:.1f}" y="{margin_t + 14}" text-anchor="end" font-size="10" fill="{PALETTE["danger"]}" font-weight="600">75% Threshold</text>')

    reg = linear_regression([p.attendance_percentage for p in points], [p.overall_percentage for p in points])
    if reg:
        y1 = reg["slope"] * 45.0 + reg["intercept"]
        y2 = reg["slope"] * 100.0 + reg["intercept"]
        body.append(
            f'  <line x1="{sx(45.0):.1f}" y1="{sy(y1):.1f}" x2="{sx(100.0):.1f}" y2="{sy(y2):.1f}" '
            f'stroke="#0F172A" stroke-width="1.5" opacity="0.65"/>'
        )
        body.append(f'  <text x="{margin_l + plot_w + 12}" y="{margin_t + 140}" class="axis">Pearson r = {reg["r"]:.3f}</text>')
        body.append(f'  <text x="{margin_l + plot_w + 12}" y="{margin_t + 158}" class="axis">R² = {reg["r_squared"]:.3f}</text>')

    for s in points:
        cx = sx(s.attendance_percentage)
        cy = sy(s.overall_percentage)
        color = department_color(s.department)
        tip = f"{s.student_id} ({s.department}): Att {s.attendance_percentage:.1f}%, Marks {s.overall_percentage:.1f}%"
        body.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{color}" fill-opacity="0.82" stroke="#FFFFFF" stroke-width="1"><title>{esc(tip)}</title></circle>')

    for i, dept in enumerate(("CSE", "ECE", "IT", "MECH")):
        ly = margin_t + 20 + i * 24
        body.append(f'  <circle cx="{margin_l + plot_w + 18}" cy="{ly - 4}" r="5" fill="{department_color(dept)}"/>')
        body.append(f'  <text x="{margin_l + plot_w + 30}" y="{ly}" class="label">{dept}</text>')

    body.append(f'  <text x="{margin_l + plot_w / 2:.1f}" y="{height - 16}" text-anchor="middle" class="label">Attendance Percentage (%)</text>')
    return svg_wrap(width, height, "Attendance vs Overall Marks Scatter Plot", body)
