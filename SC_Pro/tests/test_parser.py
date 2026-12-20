import unittest

import numpy as np

from calculator.array_engine import ArrayCalculator
from calculator.errors import CalculatorError
from calculator.parser import evaluate, evaluate_number, format_number, split_word, tokenize


class TestTokenizer(unittest.TestCase):
    def test_numbers_and_ops(self):
        self.assertEqual(tokenize("1.5+2"), [("num", 1.5), ("op", "+"), ("num", 2.0)])

    def test_bad_character(self):
        with self.assertRaises(CalculatorError):
            tokenize("2$3")

    def test_two_dots(self):
        with self.assertRaises(CalculatorError):
            tokenize("1.2.3")

    def test_split_word(self):
        self.assertEqual(split_word("pimod"), ["pi", "mod"])
        with self.assertRaises(CalculatorError):
            split_word("hello")

    def test_glued_words(self):
        self.assertEqual(evaluate("pimod21"), format_number(3.14159265358979))


class TestParser(unittest.TestCase):
    def test_precedence(self):
        self.assertEqual(evaluate("2+3*4"), "14")
        self.assertEqual(evaluate("(2+3)*4"), "20")
        self.assertEqual(evaluate("10-4-3"), "3")
        self.assertEqual(evaluate("100/10/5"), "2")

    def test_power(self):
        self.assertEqual(evaluate("2^3^2"), "512")
        self.assertEqual(evaluate("-2^2"), "-4")
        self.assertEqual(evaluate("2^-1"), "0.5")

    def test_unary(self):
        self.assertEqual(evaluate("--5"), "5")
        self.assertEqual(evaluate("+5"), "5")
        self.assertEqual(evaluate("3*-2"), "-6")

    def test_percent_factorial_mod(self):
        self.assertEqual(evaluate("50%"), "0.5")
        self.assertEqual(evaluate("200*10%"), "20")
        self.assertEqual(evaluate("5!"), "120")
        self.assertEqual(evaluate("10 mod 3"), "1")

    def test_functions(self):
        self.assertEqual(evaluate("sin(30)"), "0.5")
        self.assertEqual(evaluate("sqrt(16)"), "4")
        self.assertEqual(evaluate("log(1000)"), "3")
        self.assertEqual(evaluate("ln(e)"), "1")
        self.assertEqual(evaluate("cos(90)"), "0")

    def test_constants(self):
        self.assertEqual(evaluate("pi"), "3.1415926536")
        self.assertEqual(evaluate("2pi"), "6.2831853072")

    def test_implicit_multiplication(self):
        self.assertEqual(evaluate("2(3+4)"), "14")
        self.assertEqual(evaluate("(1+1)(2+2)"), "8")

    def test_auto_close(self):
        self.assertEqual(evaluate("(1+2"), "3")
        self.assertEqual(evaluate("sin(30"), "0.5")

    def test_variable(self):
        self.assertEqual(evaluate_number("x^2", x=0), 0)
        self.assertEqual(evaluate_number("2x", x=3), 6)

    def test_x_without_value(self):
        with self.assertRaises(CalculatorError):
            evaluate("x+1")

    def test_errors(self):
        for bad in ["", "5*", "5+", "(", ")", "2 3 )", "1/0", "sqrt(-1)", "abc", "5!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!", "ln(0)", "tan(90)"]:
            with self.subTest(bad=bad):
                with self.assertRaises(CalculatorError):
                    evaluate(bad)

    def test_arrays(self):
        calc = ArrayCalculator()
        x = np.array([1.0, 2.0, 3.0])
        np.testing.assert_allclose(evaluate_number("x^2+1", calc, x), [2, 5, 10])
        self.assertTrue(np.isnan(evaluate_number("1/(x-2)", calc, x)[1]))

    def test_no_eval_names(self):
        for bad in ["__import__('os')", "open", "print(1)"]:
            with self.assertRaises(CalculatorError):
                evaluate(bad)


class TestFormat(unittest.TestCase):
    def test_format(self):
        self.assertEqual(format_number(5.0), "5")
        self.assertEqual(format_number(0.1 + 0.2), "0.3")
        self.assertEqual(format_number(-0.0), "0")
        self.assertEqual(format_number(1e20), "1e+20")
        self.assertEqual(format_number(2.5), "2.5")

    def test_nan_inf(self):
        with self.assertRaises(CalculatorError):
            format_number(float("inf"))
        with self.assertRaises(CalculatorError):
            format_number(float("nan"))


if __name__ == "__main__":
    unittest.main()
