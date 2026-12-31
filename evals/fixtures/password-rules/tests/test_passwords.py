import unittest

from passwords import is_valid


class IsValidTest(unittest.TestCase):
    def test_accepts_an_unrelated_password(self):
        self.assertTrue(is_valid("violet-tractor-91", "marta"))

    def test_rejects_the_user_name(self):
        self.assertFalse(is_valid("violet-marta-91", "marta"))

    def test_ignores_case(self):
        self.assertFalse(is_valid("violet-MARTA-91", "marta"))


if __name__ == "__main__":
    unittest.main()
