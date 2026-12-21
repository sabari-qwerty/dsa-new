import unittest
from sum_n import sum_down, sum_up


class TestSumN(unittest.TestCase):
    def test_values(self):
        for f in (sum_down, sum_up):
            for n, want in [(0, 0), (1, 1), (3, 6), (5, 15), (100, 5050)]:
                self.assertEqual(f(n), want)

    def test_negative(self):
        for f in (sum_down, sum_up):
            self.assertEqual(f(-3), 0)

    def test_recursion_limit(self):
        for f in (sum_down, sum_up):
            with self.assertRaises(RecursionError):
                f(5000)


if __name__ == "__main__":
    unittest.main()
