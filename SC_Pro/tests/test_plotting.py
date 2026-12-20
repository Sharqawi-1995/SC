import unittest

import numpy as np

from calculator.errors import CalculatorError
from calculator.plotting import FunctionPlotter


class TestPlotter(unittest.TestCase):
    def setUp(self):
        self.p = FunctionPlotter("radians")

    def test_compute_shape(self):
        x, y = self.p.compute("x^2", -5, 5, 101)
        self.assertEqual(x.shape, y.shape)
        self.assertAlmostEqual(y[50], 0)

    def test_constant(self):
        x, y = self.p.compute("5", -1, 1, 11)
        self.assertTrue(np.all(y == 5))

    def test_sqrt_gap(self):
        x, y = self.p.compute("sqrt(x)", -4, 4, 9)
        self.assertTrue(np.isnan(y[0]))
        self.assertFalse(np.isnan(y[-1]))

    def test_tan_breaks(self):
        x, y = self.p.compute("tan(x)", -3, 3, 600)
        self.assertTrue(np.any(np.isnan(y)))

    def test_bad_range(self):
        with self.assertRaises(CalculatorError):
            self.p.compute("x", 5, 5)

    def test_validate_ok(self):
        for f in ["x", "sin(x)", "1/x", "ln(x)", "sqrt(x)", "x^2+2x+1", "5"]:
            self.p.validate(f)

    def test_validate_bad(self):
        for f in ["", "x+", "abc", "sqrt(-x^2-1)", "ln(-1-x^2)", "x$"]:
            with self.subTest(f=f):
                with self.assertRaises(CalculatorError):
                    self.p.validate(f)

    def test_degrees(self):
        self.p.set_angle_mode("degrees")
        x, y = self.p.compute("sin(x)", 0, 90, 4)
        self.assertAlmostEqual(y[-1], 1)

    def test_x_zero_ok(self):
        x, y = self.p.compute("x", -1, 1, 3)
        self.assertEqual(y[1], 0)


if __name__ == "__main__":
    unittest.main()
