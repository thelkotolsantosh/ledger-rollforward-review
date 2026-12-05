import sqlite3
import unittest
from io import StringIO
from review import HEADER, reconcile


def run(rows):
    return reconcile(StringIO(",".join(HEADER) + "\n" + rows))


class ReviewTests(unittest.TestCase):
    def test_carry_and_close(self):
        findings = run("a,2026-01,8,1,2,9\na,2025-12,5,5,0,10")["findings"]
        self.assertEqual([(r["issue"], r["delta"]) for r in findings],
                         [("closing_variance", 2), ("opening_variance", -2)])

    def test_gap(self):
        self.assertEqual(run("a,2025-12,0,0,0,0\na,2026-02,9,0,0,9")["findings"][0]["missing_months"], 1)

    def test_credit_balance(self):
        self.assertFalse(run("p,2026-01,-10,2,4,-12")["findings"])

    def test_duplicate(self):
        with self.assertRaises(sqlite3.IntegrityError):
            run("a,2026-01,0,0,0,0\na,2026-01,0,0,0,0")

    def test_month(self):
        with self.assertRaises(ValueError):
            run("a,2026-13,0,0,0,0")

    def test_fraction(self):
        with self.assertRaises(ValueError):
            run("a,2026-01,0,0.5,0,0")
