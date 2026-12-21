def fact(n):
    """Return (non-tail) version."""
    if n <= 0:
        return 1
    return n * fact(n - 1)


def fact_tail(n, acc=1):
    """Parameter (tail) version."""
    if n <= 0:
        return acc
    return fact_tail(n - 1, acc * n)
