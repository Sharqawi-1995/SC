import math

from calculator.errors import CalculatorError

ANGLE_MODES = ("degrees", "radians")
ZERO_TOLERANCE = 1e-12
MAX_FACTORIAL = 170
pi = math.pi
e = math.e


class Calculator:
    """Performs calculations on single numbers."""
    PI = pi
    E = e

    def __init__(self):
        self.angle_mode = "degrees"

    def set_angle_mode(self, mode):
        if mode not in ANGLE_MODES:
            raise CalculatorError("Angle mode must be 'degrees' or 'radians'")
        self.angle_mode = mode

    def get_angle_mode(self):
        return self.angle_mode

    def _to_radians(self, angle):
        if self.angle_mode == "degrees":
            return math.radians(angle)
        return angle

    @staticmethod
    def _clean(value):
        if abs(value) < ZERO_TOLERANCE:
            return 0.0
        return value

    def sin(self, a):
        return self._clean(math.sin(self._to_radians(a)))

    def cos(self, a):
        return self._clean(math.cos(self._to_radians(a)))

    def tan(self, a):
        angle = self._to_radians(a)
        if abs(math.cos(angle)) < ZERO_TOLERANCE:
            raise CalculatorError("Tangent is undefined at this angle")
        return self._clean(math.tan(angle))

    def log10(self, a):
        if a <= 0:
            raise CalculatorError("Logarithm is only defined for positive numbers")
        return math.log10(a)

    def ln(self, a):
        if a <= 0:
            raise CalculatorError("Logarithm is only defined for positive numbers")
        return math.log(a)

    def factorial(self, a):
        if a < 0 or a != int(a):
            raise CalculatorError("Factorial needs a non-negative whole number")
        if a > MAX_FACTORIAL:
            raise CalculatorError("Result is too large")
        return float(math.factorial(int(a)))
        # try:
        #     return float(math.factorial(int(a)))
        # except OverflowError:
        #     raise CalculatorError("Result is too large")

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
            raise CalculatorError("Cannot divide by zero")
        return a % b

    def negate(self, a):
        return -a

    def percent(self, a):
        return a / 100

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
            raise CalculatorError("Cannot raise zero to a negative")
        if a < 0 and b != int(b):
            raise CalculatorError("Result is not a real number")
        try:
            return math.pow(a, b)
        except OverflowError:
            raise CalculatorError("Result is too large")

    def square(self, a):
        return self.power(a, 2)

    def cube(self, a):
        return self.power(a, 3)
