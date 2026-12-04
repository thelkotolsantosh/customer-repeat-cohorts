from datetime import date
from io import StringIO
import unittest
from cohorts import report


class CohortTests(unittest.TestCase):
    def run_rows(self, rows):
        return report(StringIO("customer,order_date\n" + rows), date(2026, 2, 1))

    def test_cross_year_gap_and_duplicates(self):
        result = self.run_rows("a,2026-02-02\na,2025-12-31\nb,2025-12-01\na,2026-02-03")
        self.assertEqual(result, [dict(cohort="2025-12", customers=2, active_by_month=[2, 0, 1])])

    def test_future_only(self):
        self.assertEqual(self.run_rows("c,2026-03-01"), [])

    def test_invalid_day(self):
        with self.assertRaises(ValueError):
            self.run_rows("c,2026-02-30")

    def test_empty_customer(self):
        with self.assertRaises(ValueError):
            self.run_rows(",2026-02-01")

    def test_header(self):
        with self.assertRaises(ValueError):
            report(StringIO("wrong\n"), date.today())
