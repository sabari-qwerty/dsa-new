import unittest
from subsets2 import subsets


def norm(r):
    return sorted(sorted(s) for s in r)


class TestSubsets2(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(norm(subsets([1, 2, 2])), norm([[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]))

    def test_single(self):
        self.assertEqual(norm(subsets([0])), norm([[], [0]]))

    def test_all_equal(self):
        self.assertEqual(norm(subsets([3, 3, 3])), norm([[], [3], [3, 3], [3, 3, 3]]))

    def test_unsorted_input(self):
        self.assertEqual(norm(subsets([2, 1, 2])), norm([[], [1], [1, 2], [1, 2, 2], [2], [2, 2]]))

    def test_no_duplicates(self):
        self.assertEqual(len(subsets([1, 2, 3, 4])), 16)

    def test_no_repeats_in_output(self):
        r = subsets([4, 4, 4, 1, 4])
        self.assertEqual(len(r), len({tuple(s) for s in r}))
        self.assertEqual(len(r), 10)

    def test_negatives(self):
        self.assertEqual(norm(subsets([-1, -1])), norm([[], [-1], [-1, -1]]))


if __name__ == "__main__":
    unittest.main()
