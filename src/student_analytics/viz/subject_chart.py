"""SVG horizontal bar chart displaying hardest subjects by mean score."""

from __future__ import annotations

from collections.abc import Sequence

from student_analytics.models.stats import SubjectStats
from student_analytics.viz.primitives import PALETTE, esc, svg_wrap


def render_subject_difficulty_svg(subjects: Sequence[SubjectStats], limit: int = 10) -> str:
    """Render horizontal bar chart of lowest-scoring (most challenging) subjects."""
    rows = [s for s in subjects if s.mean_marks is not None][:limit]
    width, height = 760, 110 + len(rows) * 34
    margin_l, margin_r, margin_t = 250, 90, 72
    plot_w = width - margin_l - margin_r

    body = [
        '  <text x="28" y="34" class="title">10 Most Challenging Subjects by Mean Score</text>',
        '  <text x="28" y="54" class="subtitle">Valid present exam records only; ordered ascending by average marks</text>',
    ]
    for tick in (0, 25, 50, 75, 100):
        x = margin_l + (tick / 100.0) * plot_w
        body.append(f'  <line x1="{x:.1f}" y1="{margin_t}" x2="{x:.1f}" y2="{margin_t + len(rows) * 34}" stroke="{PALETTE["grid"]}" stroke-dasharray="3,3"/>')
        body.append(f'  <text x="{x:.1f}" y="{margin_t + len(rows) * 34 + 18}" text-anchor="middle" class="axis">{tick}%</text>')

    for idx, s in enumerate(rows):
        y = margin_t + idx * 34 + 6
        label = s.subject if len(s.subject) <= 30 else s.subject[:28] + ".."
        val = s.mean_marks or 0.0
        bar_w = (val / 100.0) * plot_w
        color = PALETTE["danger"] if val < 65 else PALETTE["amber"] if val < 72 else PALETTE["secondary"]
        body.append(f'  <text x="{margin_l - 10}" y="{y + 15}" text-anchor="end" class="label">{esc(label)}</text>')
        body.append(f'  <rect x="{margin_l}" y="{y}" width="{plot_w}" height="20" rx="4" fill="#F1F5F9"/>')
        body.append(f'  <rect x="{margin_l}" y="{y}" width="{bar_w:.1f}" height="20" rx="4" fill="{color}"/>')
        body.append(f'  <text x="{margin_l + plot_w + 8}" y="{y + 14}" class="value">{val:.1f}% ({s.department})</text>')
    return svg_wrap(width, height, "Most Challenging Subjects", body)
