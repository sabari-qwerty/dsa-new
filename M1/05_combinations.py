# Problem 10: Combinations (LeetCode 77)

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
