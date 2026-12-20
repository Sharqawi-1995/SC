import math
import unittest

from calculator.engine import Calculator
from calculator.errors import CalculatorError


class TestBasic(unittest.TestCase):
    def setUp(self):
        self.c = Calculator()

    def test_ops(self):
        self.assertEqual(self.c.add(2, 3), 5)
        self.assertEqual(self.c.subtract(2, 3), -1)
        self.assertEqual(self.c.multiply(2, 3), 6)
        self.assertEqual(self.c.divide(6, 3), 2)
        self.assertEqual(self.c.modulus(10, 3), 1)
        self.assertEqual(self.c.negate(4), -4)
        self.assertEqual(self.c.percent(50), 0.5)

    def test_decimals(self):
        self.assertAlmostEqual(self.c.add(0.1, 0.2), 0.3)

    def test_zero_errors(self):
        with self.assertRaises(CalculatorError):
            self.c.divide(1, 0)
        with self.assertRaises(CalculatorError):
            self.c.modulus(1, 0)
        with self.assertRaises(CalculatorError):
            self.c.reciprocal(0)


class TestScientific(unittest.TestCase):
    def setUp(self):
        self.c = Calculator()

    def test_roots_powers(self):
        self.assertEqual(self.c.sqrt(9), 3)
        self.assertEqual(self.c.square(4), 16)
        self.assertEqual(self.c.cube(3), 27)
        self.assertEqual(self.c.power(2, 10), 1024)
        self.assertEqual(self.c.reciprocal(4), 0.25)

    def test_power_errors(self):
        with self.assertRaises(CalculatorError):
            self.c.sqrt(-1)
        with self.assertRaises(CalculatorError):
            self.c.power(0, -1)
        with self.assertRaises(CalculatorError):
            self.c.power(-8, 0.5)
        with self.assertRaises(CalculatorError):
            self.c.power(10, 1000)

    def test_logs(self):
        self.assertEqual(self.c.log10(1000), 3)
        self.assertEqual(self.c.ln(1), 0)
        self.assertAlmostEqual(self.c.ln(math.e), 1)
        for bad in (0, -5):
            with self.assertRaises(CalculatorError):
                self.c.log10(bad)
            with self.assertRaises(CalculatorError):
                self.c.ln(bad)

    def test_factorial(self):
        self.assertEqual(self.c.factorial(0), 1)
        self.assertEqual(self.c.factorial(5), 120)
        for bad in (-1, 2.5, 171):
            with self.assertRaises(CalculatorError):
                self.c.factorial(bad)

    def test_trig_degrees(self):
        self.assertEqual(self.c.get_angle_mode(), "degrees")
        self.assertAlmostEqual(self.c.sin(30), 0.5)
        self.assertEqual(self.c.cos(90), 0)
        self.assertAlmostEqual(self.c.tan(45), 1)

    def test_trig_radians(self):
        self.c.set_angle_mode("radians")
        self.assertAlmostEqual(self.c.sin(math.pi / 6), 0.5)
        self.assertEqual(self.c.sin(math.pi), 0)

    def test_tan_undefined(self):
        with self.assertRaises(CalculatorError):
            self.c.tan(90)

    def test_invalid_mode(self):
        with self.assertRaises(CalculatorError):
            self.c.set_angle_mode("gradians")

    def test_constants(self):
        self.assertEqual(Calculator.PI, math.pi)
        self.assertEqual(Calculator.E, math.e)


if __name__ == "__main__":
    unittest.main()
