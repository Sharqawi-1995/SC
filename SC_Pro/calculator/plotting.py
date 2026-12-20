"""Turns a text function of x into plottable NumPy arrays."""

import numpy as np

from calculator.array_engine import ArrayCalculator
from calculator.errors import CalculatorError
from calculator.parser import evaluate_number

NEAR_RANGE = 20
NEAR_SAMPLES = 801
FAR_RANGE = 1000
FAR_SAMPLES = 401
JUMP_FACTOR = 20  # a step bigger than this * typical step is a jump (e.g. tan)


class FunctionPlotter:
    def __init__(self, angle_mode="radians"):
        self.calc = ArrayCalculator()
        self.calc.set_angle_mode(angle_mode)

    def set_angle_mode(self, mode):
        self.calc.set_angle_mode(mode)

    def compute(self, text, x_min, x_max, points=1000):
        """Return (x, y) arrays; invalid points are nan."""
        if not x_max > x_min:
            raise CalculatorError("x max must be greater than x min")
        x = np.linspace(x_min, x_max, points)
        y = evaluate_number(text, self.calc, x)
        y = np.asarray(y, dtype=float)
        if y.shape != x.shape:  # constant like "5" gives a scalar
            y = np.full(x.shape, float(y))
        y = np.where(np.isfinite(y), y, np.nan)
        return x, self.break_jumps(y)

    @staticmethod
    def break_jumps(y):
        """Insert nan where the curve jumps through an asymptote."""
        y = y.copy()
        if len(y) < 3:
            return y
        with np.errstate(all="ignore"):
            steps = np.abs(np.diff(y))
            typical = np.nanmedian(steps) if np.any(np.isfinite(steps)) else 0
            if not np.isfinite(typical) or typical == 0:
                return y
            jump = steps > JUMP_FACTOR * typical
            flips = np.signbit(y[:-1]) != np.signbit(y[1:])
            cut = np.where(jump & flips)[0]
        y[cut] = np.nan
        return y

    def validate(self, text):
        """Raise CalculatorError if the text is not a usable function of x."""
        near = np.linspace(-NEAR_RANGE, NEAR_RANGE, NEAR_SAMPLES)
        far = np.linspace(-FAR_RANGE, FAR_RANGE, FAR_SAMPLES)
        sample = np.concatenate([near, far])
        y = evaluate_number(text, self.calc, sample)
        y = np.asarray(y, dtype=float)
        if y.shape == ():
            return
        if not np.any(np.isfinite(y)):
            raise CalculatorError("Function has no valid values")
