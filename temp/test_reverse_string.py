import unittest
from reverse_string import reverse


class TestReverse(unittest.TestCase):
    def check(self, s):
        want = s[::-1]
        self.assertIsNone(reverse(s))
        self.assertEqual(s, want)

    def test_odd(self):
        self.check(list("hello"))

    def test_even(self):
        self.check(list("abcd"))

    def test_empty(self):
        self.check([])

    def test_single(self):
        self.check(["a"])

    def test_two(self):
        self.check(["a", "b"])

    def test_duplicates(self):
        self.check(list("aabb"))

    def test_deep(self):
        # depth is n/2, so 1500 chars still fit under the limit of 1000
        self.check(list("x" * 1500))
        with self.assertRaises(RecursionError):
            reverse(list("x" * 3000))


if __name__ == "__main__":
    unittest.main()
