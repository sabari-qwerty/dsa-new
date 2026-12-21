def subsets(nums):
    res = []

    def helper(arr, count):
        if count == len(nums):
            res.append(arr.copy())
            return

        helper(arr, count + 1)      # skip nums[count]
        arr.append(nums[count])     # pick
        helper(arr, count + 1)
        arr.pop()                   # undo the pick

    helper([], 0)
    return res
