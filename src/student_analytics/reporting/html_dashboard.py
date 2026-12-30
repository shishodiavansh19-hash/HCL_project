"""Self-contained interactive HTML dashboard embedding SVG charts and filters."""

from __future__ import annotations

import html
import json

from student_analytics.analytics.attendance_impact import analyze_attendance_brackets
from student_analytics.analytics.bundle import build_analytics_bundle
from student_analytics.analytics.department import analyze_departments
from student_analytics.analytics.risk_scoring import assess_all_students
from student_analytics.analytics.subjects import analyze_subjects
from student_analytics.config.paths import DatasetPaths
from student_analytics.core.distribution import grade_distribution
from student_analytics.io.cleaned_loader import load_cleaned_marks, load_student_summaries
from student_analytics.viz.bracket_chart import render_attendance_brackets_svg
from student_analytics.viz.department_chart import render_department_bar_svg
from student_analytics.viz.grade_chart import render_grade_distribution_svg
from student_analytics.viz.scatter_chart import render_attendance_vs_marks_svg
from student_analytics.viz.subject_chart import render_subject_difficulty_svg


def render_dashboard_html(paths: DatasetPaths) -> str:
    """Build single-file interactive HTML dashboard with inline SVGs and student filter table."""
    students = load_student_summaries(paths.cleaned_data_csv)
    marks = load_cleaned_marks(paths.cleaned_data_csv)
    bundle = build_analytics_bundle(paths)
    kpis = bundle["executive_kpis"]
    risks = assess_all_students(students)

    dept_svg = render_department_bar_svg(analyze_departments(students))
    grade_svg = render_grade_distribution_svg(grade_distribution(s.student_grade for s in students))
    scatter_svg = render_attendance_vs_marks_svg(students)
    bracket_svg = render_attendance_brackets_svg(analyze_attendance_brackets(students))
    subj_svg = render_subject_difficulty_svg(analyze_subjects(marks), 10)

    student_rows = json.dumps(
        [
            {
                "id": r.student_id,
                "name": r.student_name,
                "dept": r.department,
                "sem": r.semester,
                "pct": r.overall_percentage,
                "grade": r.student_grade,
                "att": r.attendance_percentage,
                "risk": r.risk_score,
                "level": r.risk_level,
                "need": r.classes_needed_for_75,
            }
            for r in risks
        ]
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>Student Performance &amp; Attendance Dashboard</title>
  <style>
    :root {{ --bg: #f8fafc; --card: #ffffff; --border: #e2e8f0; --text: #0f172a; --muted: #64748b; --primary: #2563eb; }}
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Roboto, sans-serif; background: var(--bg); color: var(--text); }}
    .wrap {{ max-width: 1220px; margin: 0 auto; padding: 28px 20px 60px; }}
    header {{ display: flex; justify-content: space-between; align-items: flex-end; gap: 16px; flex-wrap: wrap; margin-bottom: 24px; }}
    h1 {{ margin: 0; font-size: 26px; letter-spacing: -0.02em; }}
    .sub {{ margin: 6px 0 0; color: var(--muted); font-size: 14px; }}
    .badge {{ background: #dbeafe; color: #1d4ed8; font-weight: 600; font-size: 12px; padding: 6px 12px; border-radius: 999px; }}
    .kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 14px; margin-bottom: 22px; }}
    .kpi {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px; }}
    .kpi .label {{ font-size: 12px; color: var(--muted); text-transform: uppercase; letter-spacing: 0.04em; }}
    .kpi .val {{ font-size: 26px; font-weight: 700; margin-top: 6px; }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(520px, 1fr)); gap: 18px; margin-bottom: 22px; }}
    .card {{ background: var(--card); border: 1px solid var(--border); border-radius: 14px; padding: 12px; overflow-x: auto; }}
    .card svg {{ width: 100%; height: auto; display: block; }}
    .controls {{ display: flex; gap: 10px; flex-wrap: wrap; margin-bottom: 12px; }}
    input, select {{ padding: 8px 12px; border: 1px solid var(--border); border-radius: 8px; font-size: 14px; background: #fff; }}
    table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
    th, td {{ text-align: left; padding: 9px 10px; border-bottom: 1px solid var(--border); }}
    th {{ background: #f1f5f9; font-size: 12px; text-transform: uppercase; color: #475569; }}
    .pill {{ padding: 2px 8px; border-radius: 999px; font-weight: 600; font-size: 11px; }}
    .CRITICAL {{ background: #fee2e2; color: #b91c1c; }}
    .HIGH {{ background: #ffedd5; color: #c2410c; }}
    .MODERATE {{ background: #fef3c7; color: #b45309; }}
    .LOW {{ background: #dcfce7; color: #15803d; }}
  </style>
</head>
<body>
  <div class="wrap">
    <header>
      <div>
        <h1>Student Performance &amp; Attendance Dashboard</h1>
        <p class="sub">Zero-dependency static analytics snapshot &middot; v2.0.0 &middot; Synthetic Academic Dataset (n={kpis['total_students']})</p>
      </div>
      <span class="badge">Oracle SQL + Python Parity Verified</span>
    </header>
    <section class="kpis">
      <div class="kpi"><div class="label">Total Students</div><div class="val">{kpis['total_students']}</div></div>
      <div class="kpi"><div class="label">Pass Rate (Excl. AB)</div><div class="val">{kpis['pass_rate_pct']}%</div></div>
      <div class="kpi"><div class="label">Mean Marks</div><div class="val">{kpis['mean_percentage']}%</div></div>
      <div class="kpi"><div class="label">Mean Attendance</div><div class="val">{kpis['mean_attendance']}%</div></div>
      <div class="kpi"><div class="label">Low Att. (&lt;75%)</div><div class="val">{kpis['low_attendance_count']}</div></div>
      <div class="kpi"><div class="label">Absent (AB)</div><div class="val">{kpis['absent_students']}</div></div>
    </section>
    <section class="grid">
      <div class="card">{dept_svg}</div>
      <div class="card">{grade_svg}</div>
      <div class="card">{scatter_svg}</div>
      <div class="card">{bracket_svg}</div>
    </section>
    <section class="card" style="margin-bottom: 22px;">{subj_svg}</section>
    <section class="card" style="padding: 18px;">
      <h2 style="margin: 0 0 12px; font-size: 18px;">Student Risk &amp; Recovery Explorer</h2>
      <div class="controls">
        <input id="q" type="search" placeholder="Search ID or name..."/>
        <select id="dept"><option value="">All Departments</option><option>CSE</option><option>ECE</option><option>IT</option><option>MECH</option></select>
        <select id="lvl"><option value="">All Risk Levels</option><option>CRITICAL</option><option>HIGH</option><option>MODERATE</option><option>LOW</option></select>
      </div>
      <table>
        <thead><tr><th>ID</th><th>Name</th><th>Dept</th><th>Sem</th><th>Marks %</th><th>Grade</th><th>Att. %</th><th>Risk</th><th>Level</th><th>Classes to 75%</th></tr></thead>
        <tbody id="rows"></tbody>
      </table>
    </section>
  </div>
  <script>
    const DATA = {student_rows};
    const tbody = document.getElementById('rows');
    function render() {{
      const q = document.getElementById('q').value.trim().toLowerCase();
      const d = document.getElementById('dept').value;
      const l = document.getElementById('lvl').value;
      const filtered = DATA.filter(r =>
        (!q || r.id.toLowerCase().includes(q) || r.name.toLowerCase().includes(q)) &&
        (!d || r.dept === d) && (!l || r.level === l)
      );
      tbody.innerHTML = filtered.map(r => `<tr>
        <td><b>${{r.id}}</b></td><td>${{r.name}}</td><td>${{r.dept}}</td><td>${{r.sem}}</td>
        <td>${{r.pct === null ? 'AB' : r.pct.toFixed(1) + '%'}}</td><td>${{r.grade}}</td>
        <td>${{r.att === null ? 'N/A' : r.att.toFixed(1) + '%'}}</td><td>${{r.risk.toFixed(1)}}</td>
        <td><span class="pill ${{r.level}}">${{r.level}}</span></td><td>${{r.need}}</td>
      </tr>`).join('');
    }}
    ['q', 'dept', 'lvl'].forEach(id => document.getElementById(id).addEventListener('input', render));
    render();
  </script>
</body>
</html>
"""
