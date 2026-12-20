import unittest

from calculator import input_rules as r


class TestInputRules(unittest.TestCase):
    def test_dot(self):
        self.assertEqual(r.add_dot(""), "0.")
        self.assertEqual(r.add_dot("5"), "5.")
        self.assertEqual(r.add_dot("5.2"), "5.2")
        self.assertEqual(r.add_dot("5+"), "5+0.")
        self.assertEqual(r.add_dot("1.5+2"), "1.5+2.")

    def test_operator_at_start(self):
        self.assertEqual(r.add_operator("", "+"), "")
        self.assertEqual(r.add_operator("", "*"), "")
        self.assertEqual(r.add_operator("", "-"), "-")

    def test_operator_replace(self):
        self.assertEqual(r.add_operator("5+", "*"), "5*")
        self.assertEqual(r.add_operator("5*", "-"), "5*-")
        self.assertEqual(r.add_operator("5*-", "+"), "5*+")
        self.assertEqual(r.add_operator("5", "+"), "5+")
        self.assertEqual(r.add_operator("(", "+"), "(")
        self.assertEqual(r.add_operator("(", "-"), "(-")

    def test_percent_mod_paren(self):
        self.assertEqual(r.add_percent("5"), "5%")
        self.assertEqual(r.add_percent(""), "")
        self.assertEqual(r.add_percent("5+"), "5+")
        self.assertEqual(r.add_mod("5"), "5 mod ")
        self.assertEqual(r.add_mod("5+"), "5+")
        self.assertEqual(r.add_close_paren("(5"), "(5)")
        self.assertEqual(r.add_close_paren("5"), "5")

    def test_toggle_sign(self):
        self.assertEqual(r.toggle_sign(""), "-")
        self.assertEqual(r.toggle_sign("5"), "-5")
        self.assertEqual(r.toggle_sign("-5"), "5")
        self.assertEqual(r.toggle_sign("2+3"), "-(2+3)")
        self.assertEqual(r.toggle_sign("-(2+3)"), "2+3")

    def test_delete(self):
        self.assertEqual(r.delete_last("12"), "1")
        self.assertEqual(r.delete_last("sin("), "")
        self.assertEqual(r.delete_last("5 mod "), "5")
        self.assertEqual(r.delete_last(""), "")

    def test_filter(self):
        self.assertEqual(r.filter_typed("abc12+3x"), "12+3")

    def test_start(self):
        self.assertTrue(r.is_valid_start(""))
        self.assertTrue(r.is_valid_start("-5"))
        self.assertFalse(r.is_valid_start("*5"))
        self.assertFalse(r.is_valid_start("^2"))


if __name__ == "__main__":
    unittest.main()
