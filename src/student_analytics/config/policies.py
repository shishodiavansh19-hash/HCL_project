"""Grading, attendance, and ranking policies matching Oracle GRADE_POLICY."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class GradeBand:
    """Single contiguous percentage range mapped to a letter grade."""

    grade_code: str
    min_percentage: float
    max_percentage: float
    pass_flag: bool
    grade_points: float
    description: str

    def __post_init__(self) -> None:
        if not self.grade_code:
            raise ValueError("grade_code must be non-empty")
        if self.min_percentage < 0 or self.max_percentage > 100:
            raise ValueError(
                f"Grade band {self.grade_code} out of [0, 100]: "
                f"({self.min_percentage}, {self.max_percentage})"
            )
        if self.min_percentage > self.max_percentage:
            raise ValueError(
                f"Grade band {self.grade_code} has min > max: "
                f"{self.min_percentage} > {self.max_percentage}"
            )

    def matches(self, percentage: float) -> bool:
        """Return True when percentage falls within this band's inclusive bounds."""
        return self.min_percentage <= percentage <= self.max_percentage


@dataclass(frozen=True)
class GradePolicy:
    """Ordered collection of grade bands mirroring Oracle GRADE_POLICY."""

    bands: tuple[GradeBand, ...]
    absent_grade: str = "AB"
    absent_status: str = "Absent"

    def __post_init__(self) -> None:
        if not self.bands:
            raise ValueError("GradePolicy must contain at least one GradeBand")
        codes = [b.grade_code for b in self.bands]
        if len(codes) != len(set(codes)):
            raise ValueError(f"Duplicate grade_code in GradePolicy: {codes}")

    def sorted_descending(self) -> tuple[GradeBand, ...]:
        """Return grade bands ordered from highest min_percentage to lowest."""
        return tuple(sorted(self.bands, key=lambda b: b.min_percentage, reverse=True))

    def lookup(self, percentage: float) -> GradeBand:
        """Resolve a validated percentage (0..100) to its GradeBand."""
        if percentage < 0 or percentage > 100:
            raise ValueError(f"Percentage {percentage} must be between 0 and 100")
        for band in self.sorted_descending():
            if percentage >= band.min_percentage:
                return band
        raise ValueError(f"No matching GradeBand for percentage {percentage}")


DEFAULT_GRADE_POLICY = GradePolicy(
    bands=(
        GradeBand("A+", 90.00, 100.00, True, 10.0, "Outstanding"),
        GradeBand("A", 80.00, 89.99, True, 9.0, "Excellent"),
        GradeBand("B", 70.00, 79.99, True, 8.0, "Very Good"),
        GradeBand("C", 60.00, 69.99, True, 7.0, "Good"),
        GradeBand("D", 40.00, 59.99, True, 5.0, "Pass"),
        GradeBand("F", 0.00, 39.99, False, 0.0, "Fail"),
    ),
    absent_grade="AB",
    absent_status="Absent",
)


@dataclass(frozen=True)
class AttendancePolicy:
    """Attendance eligibility threshold and status label definitions."""

    eligibility_threshold: float = 75.0
    critical_threshold: float = 60.0
    eligible_label: str = "Eligible (>=75%)"
    low_label: str = "Low Attendance (<75%)"
    invalid_label: str = "Invalid / Missing"
    mismatch_tolerance: float = 0.05

    def __post_init__(self) -> None:
        if not (0 < self.eligibility_threshold <= 100):
            raise ValueError("eligibility_threshold must be in (0, 100]")
        if not (0 <= self.critical_threshold <= self.eligibility_threshold):
            raise ValueError("critical_threshold must be <= eligibility_threshold")


DEFAULT_ATTENDANCE_POLICY = AttendancePolicy()


@dataclass(frozen=True)
class RankingConfig:
    """Configuration controlling tie-handling and leaderboard slicing."""

    top_n: int = 10
    bottom_n: int = 10
    exclude_absent_from_rank: bool = True
    decimal_places: int = 2
