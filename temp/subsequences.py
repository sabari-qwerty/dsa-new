def subsequences(string_):

    sub = []

    def helper(string, count=0): 

        if len(string_) == count:
            sub.append(string) 
            return 

        helper(string, count+1)
        helper(string+string_[count], count+1)

    helper("")
    return sub


print(subsequences('abc'))
