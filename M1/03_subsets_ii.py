def subSet(nums):

    nums.sort()

    res = []

    def helper(start, path):

        res.append(path.copy())

        for i in range(start, len(nums)): 

            if i > start and nums[i-1] == nums[i]:
                continue

            path.append(nums[i])
            helper(i+1, path)
            path.pop()

    helper(0, [])


    return res


print(subSet([1, 2, 3]))
print(subSet([2, 1, 2,]))