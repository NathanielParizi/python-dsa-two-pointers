import unittest

from solution import palindrome


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertTrue(palindrome('A man, a plan, a canal: Panama!'))

    def test_case_2(self):
        self.assertFalse(palindrome('ab'))
        self.assertTrue(palindrome(''))


if __name__ == "__main__":
    unittest.main()
