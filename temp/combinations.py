# LeetCode 77 - Combinations
# Return all combinations of k numbers chosen from 1..n (any order).
# n = 4, k = 2 -> [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]


def combine(n, k):

    res = []

    def helper(num, path):

        if len(path) == k:

            res.append(path.copy())
            return 

        for i in range(num+1, n+1):

            path.append(i)
            helper(i, path)
            path.pop()

    helper(0, [])

    return res


print(combine(4, 3))