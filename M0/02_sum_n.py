def sum_down(n, total=0):
    """Version A: carry the running total down; answer is ready at the base case."""
    if n <= 0:
        return total
    return sum_down(n - 1, total + n)


def sum_up(n):
    """Version B: build the answer on the way back up."""
    if n <= 0:
        return 0
    return n + sum_up(n - 1)
