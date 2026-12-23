import unittest
from numfile import parse, summarize


class Statistics(unittest.TestCase):
    def test_summary(self):
        self.assertEqual(summarize(parse("10 -2\n4")), dict(count=3, total=12, mean=4))

    def test_bounds(self):
        self.assertEqual(summarize([0, -3], True)["low"], -3)

    def test_empty(self):
        with self.assertRaises(ValueError):
            parse(" ")

    def test_precision(self):
        self.assertEqual(summarize([1e16, 1, -1e16])["total"], 1)

    def test_infinity(self):
        for value in ("nan", "inf", "1e999"):
            with self.assertRaises(ValueError):
                parse(value)
