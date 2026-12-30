# Early-Warning Risk Scoring Methodology

Each student receives a composite academic risk score on a `0–100` scale combining three normalized risk factors:

| Factor | Weight | Scoring Rule |
|---|---|---|
| Attendance Risk | `45%` | `<60%` → 100; `60–74.99%` → 30–90 linear; `≥75%` → low taper; missing → 55 |
| Academic Marks Risk | `40%` | `<40%` → 100; `40–59.99%` → 60; `AB` → 85; `≥60%` → low taper |
| Absence Ratio Risk | `15%` | `(absent_subjects / total_subjects) * 100` |

## Risk Tiers
- **CRITICAL (`≥65.0`)**: Immediate advisor intervention recommended.
- **HIGH (`45.0–64.9`)**: Targeted attendance/academic follow-up.
- **MODERATE (`25.0–44.9`)**: Monitor next assessment cycle.
- **LOW (`<25.0`)**: On track.

## Attendance Recovery Formula
Minimum consecutive future classes required to reach 75%:

$$k = \left\lceil \frac{0.75 \times T - A}{0.25} \right\rceil$$

where $A$ is classes attended and $T$ is total classes held.
