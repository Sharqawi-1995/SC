"""NumPy version of the engine: works on whole arrays at once.

It has the same method names as Calculator, so the same Parser can use it.
Invalid points (divide by zero, sqrt of negative, ...) become nan, which
Matplotlib simply leaves as gaps in the line.
"""

import numpy as np

pi = np.pi
e = np.e


class ArrayCalculator:
    PI = np.pi
    E = np.e
    ZERO_TOLERANCE = 1e-12

    def __init__(self):
        self.angle_mode = "radians"

    def set_angle_mode(self, mode):
        if mode not in ("degrees", "radians"):
            from calculator.errors import CalculatorError
            raise CalculatorError("Angle mode must be 'degrees' or 'radians'")
        self.angle_mode = mode

    def get_angle_mode(self):
        return self.angle_mode

    def _to_radians(self, x):
        return np.radians(x) if self.angle_mode == "degrees" else np.asarray(x, dtype=float)

    @staticmethod
    def _clean(x):
        x = np.asarray(x, dtype=float)
        return np.where(np.abs(x) < ArrayCalculator.ZERO_TOLERANCE, 0.0, x)

    @staticmethod
    def _bad(x):
        """Return x with inf replaced by nan."""
        x = np.asarray(x, dtype=float)
        return np.where(np.isfinite(x), x, np.nan)

    # ---- basic ------------------------------------------------------
    def add(self, a, b):
        return np.add(a, b)

    def subtract(self, a, b):
        return np.subtract(a, b)

    def multiply(self, a, b):
        return np.multiply(a, b)

    def divide(self, a, b):
        with np.errstate(all="ignore"):
            b = np.asarray(b, dtype=float)
            safe = np.where(b == 0, np.nan, b)
            return self._bad(np.divide(a, safe))

    def modulus(self, a, b):
        with np.errstate(all="ignore"):
            b = np.asarray(b, dtype=float)
            safe = np.where(b == 0, np.nan, b)
            return np.mod(a, safe)

    def negate(self, a):
        return np.negative(a)

    def percent(self, a):
        return np.divide(a, 100)

    # ---- scientific -------------------------------------------------
    def sqrt(self, a):
        a = np.asarray(a, dtype=float)
        with np.errstate(all="ignore"):
            return np.sqrt(np.where(a < 0, np.nan, a))

    def reciprocal(self, a):
        return self.divide(1.0, a)

    def power(self, a, b):
        a = np.asarray(a, dtype=float)
        b = np.asarray(b, dtype=float)
        with np.errstate(all="ignore"):
            result = np.power(a, b)
        return self._bad(result)

    def square(self, a):
        return np.multiply(a, a)

    def cube(self, a):
        return np.multiply(np.multiply(a, a), a)

    def sin(self, a):
        return self._clean(np.sin(self._to_radians(a)))

    def cos(self, a):
        return self._clean(np.cos(self._to_radians(a)))

    def tan(self, a):
        r = self._to_radians(a)
        with np.errstate(all="ignore"):
            c = np.cos(r)
            t = np.where(np.abs(c) < self.ZERO_TOLERANCE, np.nan, np.tan(r))
        return self._clean(t)

    def log10(self, a):
        a = np.asarray(a, dtype=float)
        with np.errstate(all="ignore"):
            return self._clean(np.log10(np.where(a <= 0, np.nan, a)))

    def ln(self, a):
        a = np.asarray(a, dtype=float)
        with np.errstate(all="ignore"):
            return self._clean(np.log(np.where(a <= 0, np.nan, a)))

    def factorial(self, a):
        a = np.asarray(a, dtype=float)
        from math import factorial
        out = np.full(a.shape, np.nan)
        flat_in = a.ravel()
        flat_out = out.ravel()
        for i, v in enumerate(flat_in):
            if np.isfinite(v) and v >= 0 and v == int(v) and v <= 170:
                flat_out[i] = float(factorial(int(v)))
        return flat_out.reshape(a.shape)
