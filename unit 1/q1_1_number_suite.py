# Name: Rohit Pal
# Roll No: RU-25-11204
# Unit: 1
# Question: 1.1

"""Menu-Driven Number Theory & Pattern Suite"""


def get_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def prime_factors(n):
    factors, d = [], 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def is_prime(n):
    return n > 1 and prime_factors(n) == [n]


def is_armstrong(n):
    digits = str(n)
    return n == sum(int(d) ** len(digits) for d in digits)


def is_palindrome(n):
    return str(n) == str(n)[::-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def pyramid(rows):
    for i in range(1, rows + 1):
        print(" " * (rows - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()


MENU = """
===== Number Theory & Pattern Suite =====
1. Prime factors & prime check
2. Armstrong & Palindrome check
3. GCD / LCM
4. Numeric pyramid
5. (Reserved for future option)
0. Exit"""

while True:
    print(MENU)
    choice = input("Enter choice: ").strip()
    if choice not in {"0", "1", "2", "3", "4", "5"}:
        print("  Invalid choice, try again.")
        continue                      # re-prompt on invalid choice
    if choice == "0":
        print("Goodbye!")
        break                         # exit
    if choice == "1":
        n = get_int("Enter a number (>=2): ", 2)
        print(f"  Prime factors of {n}: {prime_factors(n)}")
        print(f"  {n} is {'' if is_prime(n) else 'not '}prime")
    elif choice == "2":
        n = get_int("Enter a non-negative number: ", 0)
        print(f"  Armstrong: {is_armstrong(n)} | Palindrome: {is_palindrome(n)}")
    elif choice == "3":
        a = get_int("First number (>0): ", 1)
        b = get_int("Second number (>0): ", 1)
        g = gcd(a, b)
        print(f"  GCD = {g}, LCM = {a * b // g}")
    elif choice == "4":
        pyramid(get_int("Number of rows (>0): ", 1))
    elif choice == "5":
        pass                          # placeholder for a future option
