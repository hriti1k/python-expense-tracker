import unittest
from decimal import Decimal
from expense import summarize
class ExpenseTest(unittest.TestCase):
    def test_totals(self):
        self.assertEqual(summarize([("Food", "10.10"), ("food", "2.20")]), {"food": Decimal("12.30")})
    def test_negative(self):
        with self.assertRaises(ValueError): summarize([("food", "-1")])
    def test_empty(self):
        self.assertEqual(summarize([]), {})
if __name__ == "__main__": unittest.main()
