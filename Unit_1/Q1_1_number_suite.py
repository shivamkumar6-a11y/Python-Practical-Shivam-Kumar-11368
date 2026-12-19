# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 1 | Question: 1.1
# Menu-Driven Number Theory & Pattern Suite

def read_int(prompt, minimum=None):
    """Read an integer with explicit type casting and validation."""
    while True:
        try:
            value = int(input(prompt))          # explicit type casting
        except ValueError:
            print("  Invalid input. Please enter a whole number.")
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
    return sum(int(d) ** len(digits) for d in digits) == n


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


def main():
    while True:
        print("\n===== NUMBER SUITE =====")
        print("a) Prime factors & prime check")
        print("b) Armstrong & Palindrome check")
        print("c) GCD / LCM")
        print("d) Numeric pyramid")
        print("e) Future option (coming soon)")
        print("q) Quit")
        choice = input("Enter choice: ").strip().lower()

        if choice == "a":
            n = read_int("Enter a number (>=2): ", 2)
            print("Prime factors:", prime_factors(n))
            print("Is prime?", "Yes" if is_prime(n) else "No")
        elif choice == "b":
            n = read_int("Enter a non-negative number: ", 0)
            print("Armstrong:", "Yes" if is_armstrong(n) else "No")
            print("Palindrome:", "Yes" if is_palindrome(n) else "No")
        elif choice == "c":
            a = read_int("First number (>=1): ", 1)
            b = read_int("Second number (>=1): ", 1)
            g = gcd(a, b)
            print(f"GCD = {g}, LCM = {a * b // g}")
        elif choice == "d":
            pyramid(read_int("Number of rows (>=1): ", 1))
        elif choice == "e":
            pass                                # placeholder for a future option
        elif choice == "q":
            print("Goodbye!")
            break                               # exit the program
        else:
            print("  Invalid choice, try again.")
            continue                            # re-prompt


if __name__ == "__main__":
    main()
