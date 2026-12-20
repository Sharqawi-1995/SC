"""Scalar calculator engine. Pure math, no Tkinter."""

import math

from calculator.errors import CalculatorError

pi = math.pi
e = math.e


class Calculator:
    PI = math.pi
    E = math.e
    ZERO_TOLERANCE = 1e-12
    MAX_FACTORIAL = 170

    def __init__(self):
        self.angle_mode = "degrees"

    # ---- angle mode -------------------------------------------------
    def set_angle_mode(self, mode):
        if mode not in ("degrees", "radians"):
            raise CalculatorError("Angle mode must be 'degrees' or 'radians'")
        self.angle_mode = mode

    def get_angle_mode(self):
        return self.angle_mode

    def _to_radians(self, value):
        return math.radians(value) if self.angle_mode == "degrees" else value

    @staticmethod
    def _clean(value):
        """Turn tiny floating point noise (like 6e-17) into 0."""
        if abs(value) < Calculator.ZERO_TOLERANCE:
            return 0.0
        return value

    # ---- basic ------------------------------------------------------
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise CalculatorError("Cannot divide by zero")
        return a / b

    def modulus(self, a, b):
        if b == 0:
            raise CalculatorError("Cannot take modulus by zero")
        return a % b

    def negate(self, a):
        return -a

    def percent(self, a):
        return a / 100

    # ---- scientific -------------------------------------------------
    def sqrt(self, a):
        if a < 0:
            raise CalculatorError("Cannot take the square root of a negative number")
        return math.sqrt(a)

    def reciprocal(self, a):
        if a == 0:
            raise CalculatorError("Cannot divide by zero")
        return 1 / a

    def power(self, a, b):
        if a == 0 and b < 0:
            raise CalculatorError("Cannot divide by zero")
        if a < 0 and b != int(b):
            raise CalculatorError("Negative base needs a whole-number exponent")
        try:
            return math.pow(a, b)
        except OverflowError:
            raise CalculatorError("Result is too large")

    def square(self, a):
        return a * a

    def cube(self, a):
        return a * a * a

    def sin(self, a):
        return self._clean(math.sin(self._to_radians(a)))

    def cos(self, a):
        return self._clean(math.cos(self._to_radians(a)))

    def tan(self, a):
        r = self._to_radians(a)
        if abs(math.cos(r)) < self.ZERO_TOLERANCE:
            raise CalculatorError("Tangent is undefined at this angle")
        return self._clean(math.tan(r))

    def log10(self, a):
        if a <= 0:
            raise CalculatorError("Logarithm needs a positive number")
        return self._clean(math.log10(a))

    def ln(self, a):
        if a <= 0:
            raise CalculatorError("Logarithm needs a positive number")
        return self._clean(math.log(a))

    def factorial(self, a):
        if a < 0 or a != int(a):
            raise CalculatorError("Factorial needs a non-negative whole number")
        if a > self.MAX_FACTORIAL:
            raise CalculatorError("Factorial is too large (max 170)")
        return float(math.factorial(int(a)))
