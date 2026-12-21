def reverse(s, L=0, R=None):
    if R is None:
        R = len(s) - 1
    if L >= R:
        return
    # swap s[L] and s[R]
    s[L], s[R] = s[R], s[L]

    reverse(s, L + 1, R - 1)
