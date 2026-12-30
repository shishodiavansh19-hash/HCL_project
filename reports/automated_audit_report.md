# Automated Analytics & Integrity Audit Report

Generated automatically by `student-analytics build` from live repository datasets.

## Validation Summary

| Layer | Status | Details |
|---|---|---|
| CSV Schema & Quality | PASS | 5 checks, 0 errors, 0 warnings |
| Oracle SQL Static Audit | PASS | 5 checks, 0 errors, 0 warnings |
| SQLite vs Python Parity | PASS | 8 passed, 0 failed |

## Executive KPIs

| Metric | Value |
|---|---|
| Total Students | 120 |
| Appeared (Non-Absent) | 116 |
| Fully Absent (`AB`) | 4 |
| Pass Rate (Excluding AB) | 95.69% |
| Mean Overall Percentage | 77.29% |
| Median Overall Percentage | 80.4% |
| Mean Attendance | 83.06% |
| Low Attendance (`<75%`) Students | 19 |
| Attendance vs Marks Correlation (`r`) | 0.5611 |

## Department Breakdown

| Department | Students | Present | Absent | Pass Rate | Mean Marks | Mean Att. | Low Att. |
|---|---|---|---|---|---|---|---|
| CSE | 30 | 29 | 1 | 96.55% | 80.56% | 84.08% | 3 |
| ECE | 30 | 29 | 1 | 96.55% | 75.71% | 82.93% | 5 |
| IT | 30 | 29 | 1 | 96.55% | 75.62% | 81.49% | 6 |
| MECH | 30 | 29 | 1 | 93.1% | 77.28% | 83.75% | 5 |

## Early-Warning Risk Levels

| Risk Level | Students |
|---|---|
| CRITICAL | 4 |
| HIGH | 16 |
| MODERATE | 8 |
| LOW | 92 |

## Absent-Student Impact Analysis

- Accurate Mean (AB excluded): **77.2%**
- Naive Mean (AB forced to 0): **74.07%**
- Distortion Avoided: **+3.13 percentage points**
