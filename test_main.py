import unittest
from main import add


class TestAddition(unittest.TestCase):

    def test_positive_numbers(self):
        result = add(2, 3)
        self.assertEqual(result, 5)

    def test_negative_numbers(self):
        result = add(-5, -3)
        self.assertEqual(result, -8)

    def test_zero(self):
        result = add(10, 0)
        self.assertEqual(result, 10)


if __name__ == "__main__":
    unittest.main()
