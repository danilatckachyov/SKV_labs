import unittest
from calc import add


class TestAddition(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative(self):
        self.assertEqual(add(-6, 2), -4)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)
