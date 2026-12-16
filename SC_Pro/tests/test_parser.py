import unittest

from calculator.errors import CalculatorError
from calculator.parser import tokenize


class TestTokenize(unittest.TestCase):
    def test_integer(self):
        self.assertEqual(tokenize("12"), [("num", 12.0)])

    def test_decimal(self):
        self.assertEqual(tokenize("3.5"), [("num", 3.5)])

    def test_operators_and_brackets(self):
        self.assertEqual(tokenize("(1+2)"), [
            ("op", "("), ("num", 1.0), ("op", "+"), ("num", 2.0), ("op", ")"),
        ])

    def test_spaces_are_ignored(self):
        self.assertEqual(tokenize("1 + 2"), tokenize("1+2"))

    def test_empty_text(self):
        self.assertEqual(tokenize(""), [])

    def test_bad_character(self):
        with self.assertRaises(CalculatorError):
            tokenize("2$3")

    def test_two_dots_in_a_number(self):
        with self.assertRaises(CalculatorError):
            tokenize("1.2.3")