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

class TestWords(unittest.TestCase):
    def test_function(self):
        self.assertEqual(tokenize("sin"), [("func", "sin")])

    def test_constants(self):
        self.assertEqual(tokenize("pi"), [("const", "pi")])
        self.assertEqual(tokenize("e"), [("const", "e")])

    def test_variable(self):
        self.assertEqual(tokenize("x"), [("var", "x")])

    def test_mod(self):
        self.assertEqual(tokenize("10mod3"),
                         [("num", 10.0), ("op", "mod"), ("num", 3.0)])

    def test_case_is_ignored(self):
        self.assertEqual(tokenize("SIN"), tokenize("sin"))

    def test_glued_words(self):
        self.assertEqual(tokenize("pimod"), [("const", "pi"), ("op", "mod")])

    def test_unknown_word(self):
        with self.assertRaises(CalculatorError):
            tokenize("foo")

    def test_rejects_code(self):
        for text in ["__import__('os')", "open('file')", "exec"]:
            with self.subTest(text=text):
                with self.assertRaises(CalculatorError):
                    tokenize(text)