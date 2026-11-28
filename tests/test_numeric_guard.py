import sys
import os
import unittest

sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
)

from chatbot.numeric_guard import extract_numbers, numeric_guard


class TestNumericGuard(unittest.TestCase):

    def test_allows_numbers_present_in_evidence(self):
        self.assertTrue(
            numeric_guard("The fee is 50000", "The fee is 50000")
        )

    def test_blocks_unsupported_numbers(self):
        self.assertFalse(
            numeric_guard("The fee is 50000", "The fee is 45000")
        )

    def test_allows_answer_without_numbers(self):
        self.assertTrue(
            numeric_guard(
                "Please check the official notice",
                "The fee is 50000"
            )
        )

    def test_extracts_comma_and_decimal_numbers(self):
        self.assertEqual(
            extract_numbers("Fee is 1,20,000 and rate is 2.5"),
            {"1,20,000", "2.5"}
        )


if __name__ == "__main__":
    unittest.main()
