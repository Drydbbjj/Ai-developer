
import sys
import os
import unittest

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from resume_matcher.ranker import load_data, calculate_match
from resume_matcher.fairness_report import evaluate_fairness


class TestResumeMatcher(unittest.TestCase):

    def setUp(self):
        self.resumes, self.jobs = load_data()

    def test_resume_count(self):
        self.assertEqual(len(self.resumes), 30)

    def test_job_count(self):
        self.assertEqual(len(self.jobs), 5)

    def test_match_score_range(self):
        score = calculate_match(
            self.resumes[0], self.jobs[0]
        )["match_score"]

        self.assertGreaterEqual(score, 0)
        self.assertLessEqual(score, 100)

    def test_career_break_does_not_change_score(self):
        for resume in self.resumes:
            job = self.jobs[0]
            original_score = calculate_match(
                resume, job
            )["match_score"]

            modified_resume = resume.copy()
            modified_resume["career_break"] = None

            modified_score = calculate_match(
                modified_resume, job
            )["match_score"]

            self.assertEqual(original_score, modified_score)

    def test_fairness_report(self):
        report = evaluate_fairness(
            self.resumes, self.jobs
        )

        self.assertFalse(
            report["career_break_score_penalty_detected"]
        )


if __name__ == "__main__":
    unittest.main()

