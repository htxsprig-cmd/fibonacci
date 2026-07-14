#!/usr/bin/env python3
"""Generate Fibonacci terms for a user-entered number of terms."""


def generate_fibonacci(count: int) -> list[int]:
    if count <= 0:
        return []
    if count == 1:
        return [0]

    a, b = 0, 1
    terms = []

    for _ in range(count):
        terms.append(a)
        a, b = b, a + b

    return terms


if __name__ == "__main__":
    raw_count = input("How many Fibonacci terms do you want? ")

    try:
        count = int(raw_count)
    except ValueError:
        print("Please enter a whole number.")
        raise SystemExit(1)

    terms = generate_fibonacci(count)
    print(" ".join(str(term) for term in terms))
