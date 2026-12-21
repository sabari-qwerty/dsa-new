def is_pal(s, l, r):

    if l >= r: 
        return True

    if s[l] != s[r]: return False

    return is_pal(s, l +1, r -1)


testCase = {
    "aba": True,
    "abba": True,
    "abc": False,
    "abca": False,
    "": True,
    "a": True,
    "madam": True,
    "ab": False
}


for i in testCase: 

    if is_pal(i, 0, len(i)-1) == testCase[i]: 
        print("🟩 test case pass")

    else: 
        print("🟥 test case failed")