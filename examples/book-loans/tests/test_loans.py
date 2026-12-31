import unittest
from datetime import date
from decimal import Decimal

from book_loans import due_date, late_fee


class DueDateTest(unittest.TestCase):
    def test_is_14_days_after_the_loan(self):
        self.assertEqual(due_date(date(2030, 3, 1)), date(2030, 3, 15))

    def test_crosses_the_end_of_the_year(self):
        self.assertEqual(due_date(date(2030, 12, 25)), date(2031, 1, 8))


class LateFeeTest(unittest.TestCase):
    def test_charges_per_day_late(self):
        self.assertEqual(
            late_fee(date(2030, 3, 15), date(2030, 3, 18)), Decimal("1.50")
        )

    def test_is_zero_on_the_due_date(self):
        self.assertEqual(late_fee(date(2030, 3, 15), date(2030, 3, 15)), 0)

    def test_is_zero_before_the_due_date(self):
        self.assertEqual(late_fee(date(2030, 3, 15), date(2030, 3, 10)), 0)


if __name__ == "__main__":
    unittest.main()
