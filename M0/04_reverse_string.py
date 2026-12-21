def reverse(s, L=0, R=None):
    if R is None:
        R = len(s) - 1
    if L >= R:
        return
    # swap s[L] and s[R]
    s[L], s[R] = s[R], s[L]

    reverse(s, L + 1, R - 1)


def reverse_loop(s):
    L, R = 0, len(s) - 1
    while L < R:
        s[L], s[R] = s[R], s[L]
        L, R = L + 1, R - 1
