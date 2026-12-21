# Problem 1: Print numbers 1 -> N (recursion)
# Write your code below. Don't change the function names.

def recursion(n):

    if n <= 0: return 

    recursion(n-1)

    print(n)

def recursion_up(i, n):

    if i > n: return 

    print(i)

    recursion_up(i+1, n)


if __name__ == "__main__":
    print("Version A, N=5:")
    recursion(5)
    print("Version B, N=5:")
    recursion_up(1, 5)
