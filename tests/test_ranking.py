"""Unit tests for RANK(), DENSE_RANK(), partition ranking, and tie-preserving toppers."""

import unittest

from student_analytics.core.leaderboard import bottom_students, top_students
from student_analytics.core.partition_ranker import department_toppers, rank_within_department
from student_analytics.core.ranking import compute_ranks
from student_analytics.core.toppers import class_toppers, tied_rank_groups
from tests.helpers import make_student


class TestRanking(unittest.TestCase):
    def test_rank_and_dense_rank_ties(self) -> None:
        ranks = compute_ranks([("S1", 95.0), ("S2", 90.0), ("S3", 90.0), ("S4", 85.0), ("S5", None)])
        self.assertEqual(ranks["S1"], (1, 1))
        self.assertEqual(ranks["S2"], (2, 2))
        self.assertEqual(ranks["S3"], (2, 2))
        self.assertEqual(ranks["S4"], (4, 3))
        self.assertEqual(ranks["S5"], (None, None))

    def test_partition_and_toppers(self) -> None:
        students = [
            make_student("S1", department="CSE", overall_percentage=94.0, rank=1, dense_rank=1),
            make_student("S2", department="CSE", overall_percentage=94.0, rank=1, dense_rank=1),
            make_student("S3", department="IT", overall_percentage=88.0, rank=3, dense_rank=2),
        ]
        self.assertEqual(len(class_toppers(students)), 2)
        self.assertEqual(tied_rank_groups(students), {1: ["S1", "S2"]})
        self.assertEqual(rank_within_department(students)["S3"], (1, 1))
        self.assertEqual(len(department_toppers(students)["IT"]), 1)
        self.assertEqual(top_students(students, 1)[0].student_id, "S1")
        self.assertEqual(bottom_students(students, 1)[0].student_id, "S3")
