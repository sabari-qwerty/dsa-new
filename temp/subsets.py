def subsets(nums):
    nums.sort()

    res = set()

    def helper(arr, count):

        if count == len(nums):
            res.add(tuple(arr))
            return

        helper(arr, count+1)
        arr.append(nums[count])
        helper(arr, count+1)
        arr.pop()


    helper([], 0)


    return [ list(i) for i in res]

print(subsets([1,2,2
               ]))
print(subsets([]))
print(subsets([0]))
