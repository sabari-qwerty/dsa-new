import math
import unittest
from fact import fact, fact_tail


class TestFact(unittest.TestCase):
    def test_values(self):
        for f in (fact, fact_tail):
            for n in (0, 1, 2, 3, 5, 10):
                self.assertEqual(f(n), math.factorial(n))

    def test_negative_returns_1(self):
        for f in (fact, fact_tail):
            self.assertEqual(f(-3), 1)

    def test_recursion_limit(self):
        for f in (fact, fact_tail):
            with self.assertRaises(RecursionError):
                f(5000)


if __name__ == "__main__":
    unittest.main()
