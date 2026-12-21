import unittest

from subsets import subsets


def norm(result):
    return sorted(sorted(s) for s in result)


class TestSubsets(unittest.TestCase):
    def test_three(self):
        expected = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        self.assertEqual(norm(subsets([1, 2, 3])), norm(expected))

    def test_single(self):
        self.assertEqual(norm(subsets([0])), norm([[], [0]]))

    def test_negative(self):
        expected = [[], [-1], [5], [-1, 5]]
        self.assertEqual(norm(subsets([-1, 5])), norm(expected))

    def test_count_max(self):
        self.assertEqual(len(subsets(list(range(10)))), 1024)

    def test_no_shared_lists(self):
        result = subsets([1, 2, 3])
        self.assertEqual(len({id(s) for s in result}), len(result))

    def test_input_not_modified(self):
        nums = [1, 2, 3]
        subsets(nums)
        self.assertEqual(nums, [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
