import unittest

from subsequences_rec import subsequences


class TestSubsequences(unittest.TestCase):
    def check(self, s, expected):
        self.assertEqual(sorted(subsequences(s)), sorted(expected))

    def test_empty(self):
        self.check("", [""])

    def test_single(self):
        self.check("a", ["", "a"])

    def test_two(self):
        self.check("ab", ["", "a", "b", "ab"])

    def test_three(self):
        self.check("abc", ["", "a", "b", "c", "ab", "ac", "bc", "abc"])

    def test_order_kept(self):
        self.check("cba", ["", "c", "b", "a", "cb", "ca", "ba", "cba"])

    def test_duplicates_kept(self):
        self.check("aa", ["", "a", "a", "aa"])

    def test_count(self):
        self.assertEqual(len(subsequences("abcdefghij")), 2 ** 10)


if __name__ == "__main__":
    unittest.main()
