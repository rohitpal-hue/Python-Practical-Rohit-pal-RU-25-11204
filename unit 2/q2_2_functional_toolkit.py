# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 2
# Question: 2.2

"""Functional Data Pipeline & Recursive Toolkit"""
from functools import reduce

operations_count = 0          # global scope tracker


def track():
    global operations_count
    operations_count += 1


# ---- (a) recursion
def fibonacci(n):
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    return 1 if n <= 1 else n * factorial(n - 1)


def rec_sum(lst):
    return 0 if not lst else lst[0] + rec_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    high = len(lst) - 1 if high is None else high
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---- (b) arguments & scope
def greet(name, greeting="Hello", punctuation="!"):
    local_msg = f"{greeting}, {name}{punctuation}"    # local variable
    track()
    return local_msg


def get_numbers(prompt="Enter numbers separated by spaces: "):
    while True:
        try:
            return [float(x) for x in input(prompt).split()]
        except ValueError:
            print("  Please enter only numbers.")


def pipeline(data):
    no_negatives = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x % 2 == 0, no_negatives))
    discounted = list(map(lambda x: round(x * 0.9, 2), no_negatives))
    squared = list(map(lambda x: x ** 2, evens))
    total = reduce(lambda a, b: a + b, no_negatives, 0)
    print("  Cleaned (no negatives):", no_negatives)
    print("  Evens:", evens)
    print("  10% discounted values:", discounted)
    print("  Squares of evens:", squared)
    print("  Sum of cleaned data:", total)
    track()


def to_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("  Enter a whole number.")


while True:
    print("\n1. Recursion toolkit  2. Arguments & scope  3. Data pipeline  0. Exit")
    ch = input("Choice: ").strip()
    if ch == "1":
        n = to_int("n (0-25): ")
        print("  Fibonacci:", [fibonacci(i) for i in range(n + 1)])
        print("  Factorial:", factorial(n))
        nums = sorted(int(x) for x in get_numbers("List of numbers: "))
        print("  Recursive sum:", rec_sum(nums), "| sorted:", nums)
        t = to_int("Search for: ")
        print("  Binary search index:", binary_search(nums, t))
        track()
    elif ch == "2":
        print(" ", greet("Asha"))
        print(" ", greet("Ravi", "Welcome"))
        print(" ", greet(punctuation="?", name="Meera", greeting="Hi"))   # keyword args
        print("  Total operations so far:", operations_count)
    elif ch == "3":
        pipeline(get_numbers())
    elif ch == "0":
        print("Total operations executed:", operations_count)
        break
    else:
        print("  Invalid choice.")
