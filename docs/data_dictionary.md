# Data Dictionary

Canonical column definitions for `datasets/cleaned_student_data.csv` (600 rows, 120 students, 20 columns).

| Column | Type | Description |
|---|---|---|
| `student_id` | string | Unique identifier (`STU1001`..`STU1120`) |
| `student_name` | string | Normalized Title Case student name |
| `department` | enum | `CSE`, `ECE`, `IT`, `MECH` |
| `semester` | int | Academic semester (`3` or `4` in synthetic cohort) |
| `subject` | string | Subject title |
| `marks_obtained` | float/null | Numeric exam score; `NULL` when Absent or quarantined |
| `maximum_marks` | float | Maximum marks (100) |
| `exam_status` | enum | `Present` or `Absent` |
| `marks_quality_flag` | enum | `VALID`, `ABSENT`, `INVALID_MARKS_QUARANTINED`, `MISSING_MARKS_QUARANTINED` |
| `subject_percentage` | float/null | `(marks_obtained / maximum_marks) * 100` |
| `total_classes` | int | Total scheduled classes |
| `attended_classes` | int/null | Classes attended |
| `attendance_percentage` | float/null | `(attended_classes / total_classes) * 100` |
| `attendance_quality_flag` | enum | `VALID`, `RECALCULATED`, `IMPUTED`, `INVALID_ATTENDANCE_QUARANTINED`, `MISSING_ATTENDANCE_QUARANTINED` |
| `attendance_status` | enum | `Eligible (>=75%)`, `Low Attendance (<75%)`, `Invalid / Missing` |
| `student_overall_percentage` | float/null | Mean of valid subject percentages (excludes AB) |
| `student_grade` | enum | `A+`, `A`, `B`, `C`, `D`, `F`, `AB` |
| `student_pass_status` | enum | `Pass`, `Fail`, `Absent` |
| `student_rank` | int/null | Standard competition rank (`RANK()`) |
| `student_dense_rank` | int/null | Dense rank (`DENSE_RANK()`) |
