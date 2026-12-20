import unittest

import numpy as np

from calculator.array_engine import ArrayCalculator


class TestArrayCalculator(unittest.TestCase):
    def setUp(self):
        self.c = ArrayCalculator()
        self.x = np.array([-1.0, 0.0, 1.0, 4.0])

    def test_arithmetic(self):
        np.testing.assert_allclose(self.c.add(self.x, 1), [0, 1, 2, 5])
        np.testing.assert_allclose(self.c.square(self.x), [1, 0, 1, 16])
        np.testing.assert_allclose(self.c.cube(self.x), [-1, 0, 1, 64])

    def test_divide_by_zero_is_nan(self):
        r = self.c.reciprocal(self.x)
        self.assertTrue(np.isnan(r[1]))
        np.testing.assert_allclose(r[[0, 2, 3]], [-1, 1, 0.25])

    def test_sqrt_negative_is_nan(self):
        r = self.c.sqrt(self.x)
        self.assertTrue(np.isnan(r[0]))
        self.assertEqual(r[3], 2)

    def test_log_invalid_is_nan(self):
        self.assertTrue(np.isnan(self.c.ln(self.x)[0]))
        self.assertTrue(np.isnan(self.c.log10(self.x)[1]))

    def test_trig_radians_default(self):
        np.testing.assert_allclose(self.c.sin(np.array([0.0, np.pi / 2])), [0, 1], atol=1e-12)

    def test_trig_degrees(self):
        self.c.set_angle_mode("degrees")
        np.testing.assert_allclose(self.c.sin(np.array([30.0])), [0.5])

    def test_tan_asymptote_nan(self):
        self.assertTrue(np.isnan(self.c.tan(np.array([np.pi / 2]))[0]))

    def test_power(self):
        r = self.c.power(self.x, 2)
        np.testing.assert_allclose(r, [1, 0, 1, 16])
        self.assertTrue(np.isnan(self.c.power(np.array([-8.0]), 0.5)[0]))

    def test_factorial(self):
        r = self.c.factorial(np.array([0.0, 5.0, -1.0, 2.5]))
        self.assertEqual(r[0], 1)
        self.assertEqual(r[1], 120)
        self.assertTrue(np.isnan(r[2]) and np.isnan(r[3]))

    def test_modulus(self):
        r = self.c.modulus(np.array([5.0, 5.0]), np.array([3.0, 0.0]))
        self.assertEqual(r[0], 2)
        self.assertTrue(np.isnan(r[1]))


if __name__ == "__main__":
    unittest.main()
