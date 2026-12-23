# Problem 9: Letter Combinations of a Phone Number
def letter_combinations(digits):

    if len(digits) == 0: return []

    ans = []

    hashMap = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz"
    }



    def helper(num, path):

        if num == len(digits):
            ans.append("".join(path))
            return 
        for i in hashMap[digits[num]]:
            path.append(i)
            helper(num+1, path)
            path.pop()

    helper(0,[])

    return ans 


print(letter_combinations(""))