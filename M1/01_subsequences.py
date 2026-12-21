def subsequences(string_):

    sub = []

    def helper(string, count=0):

        if len(string_) == count:
            sub.append(string)
            return

        helper(string, count + 1)                  # not pick
        helper(string + string_[count], count + 1)  # pick

    helper("")
    return sub


if __name__ == "__main__":
    print(subsequences('abc'))
