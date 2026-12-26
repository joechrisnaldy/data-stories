"""The quote checker as a test: every stored quote passes the gate's rule, and the rule can fail."""
import contextlib
import io
import unittest
from unittest import mock

import check_provenance

HANDBOOK = "sources/en-heesi-2025/heesi-2025.txt"
# counted apart from the checker: grep -o "Household" on the stored text gives 25
HOUSEHOLD_COUNT = 25


class ProvenanceTest(unittest.TestCase):
    def test_all_quotes_pass(self) -> None:
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            self.assertEqual(check_provenance.main(), 0)
        self.assertIn("565 quotes checked, 0 failed", printed.getvalue())

    def test_main_reports_failures(self) -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            with mock.patch.object(check_provenance, "quote_fails", return_value="occurs 0 times"):
                self.assertEqual(check_provenance.main(), 1)
            real = check_provenance.csv_rows
            wrong = lambda path: [(row, doc, quote, value and value + "9") for row, doc, quote, value in real(path)]
            with mock.patch.object(check_provenance, "csv_rows", side_effect=wrong):
                self.assertEqual(check_provenance.main(), 1)

    def test_checker_can_fail(self) -> None:
        fails = check_provenance.quote_fails
        self.assertEqual(fails(HANDBOOK, "this sentence is not in the handbook"), "occurs 0 times")
        self.assertEqual(fails(HANDBOOK, "Household"), f"occurs {HOUSEHOLD_COUNT} times")
        self.assertEqual(fails(HANDBOOK, "Gasoline2) (RON 9"), "does not start and end on whole tokens")
        self.assertEqual(fails(HANDBOOK, "Gasoline2) (RON 90)"), "")


if __name__ == "__main__":
    unittest.main()
