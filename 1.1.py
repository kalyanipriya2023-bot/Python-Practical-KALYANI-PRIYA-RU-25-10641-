import math
def get_int_input(prompt: str) -> int:
    while True:
        raw = input(prompt).strip()
        try:
            return int(raw)
        except ValueError:
            print("Invalid integer input. Please try again.")


def prime_factors_and_check(n: int) -> None:
    if n <= 1:
        print(f"{n} is neither prime nor composite.")
        return
    is_prime = True
    for i in range(2, int(math.isqrt(n)) + 1):
        if n % i == 0:
            is_prime = False
            break
    print(f"Prime check: {n} is {'Prime' if is_prime else 'Not Prime'}.")

    temp = abs(n)
    factors = []
    d = 2
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    print(f"Prime factors of {n}: {factors}")


def armstrong_and_palindrome(n: int) -> None:
    s = str(abs(n))
    power = len(s)
    arm_sum = sum(int(ch) ** power for ch in s)
    is_armstrong = (arm_sum == abs(n))
    is_palindrome = (s == s[::-1])
    print(f"Armstrong check: {is_armstrong} (sum={arm_sum})")
    print(f"Palindrome check: {is_palindrome}")


def gcd_lcm_suite(a: int, b: int) -> None:
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    gcd_val = x
    lcm_val = 0 if gcd_val == 0 else abs(a * b) // gcd_val
    print(f"GCD({a}, {b}) = {gcd_val}, LCM({a}, {b}) = {lcm_val}")


def numeric_pyramid(rows: int) -> None:
    for i in range(1, rows + 1):
        spaces = "  " * (rows - i)
        asc = " ".join(str(k) for k in range(1, i + 1))
        desc = " ".join(str(k) for k in range(i - 1, 0, -1))
        line = asc + (" " + desc if desc else "")
        print(spaces + line)


def main() -> None:
    while True:
        print("\n--- Number Theory & Pattern Suite ---")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome verification")
        print("3. GCD & LCM calculation")
        print("4. Numeric pyramid pattern")
        print("5. Future option (placeholder)")
        print("0. Exit")

        choice = input("Enter choice: ").strip()
        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("Invalid choice. Re-prompting...")
            continue

        if choice == "0":
            print("Exiting suite.")
            break
        elif choice == "1":
            n = get_int_input("Enter integer: ")
            prime_factors_and_check(n)
        elif choice == "2":
            n = get_int_input("Enter integer: ")
            armstrong_and_palindrome(n)
        elif choice == "3":
            a = get_int_input("Enter first integer: ")
            b = get_int_input("Enter second integer: ")
            gcd_lcm_suite(a, b)
        elif choice == "4":
            rows = get_int_input("Enter pyramid rows (1-10): ")
            numeric_pyramid(max(1, min(rows, 10)))
        elif choice == "5":
            pass
            print("Reserved for future release.")


if __name__ == "__main__":
    main()