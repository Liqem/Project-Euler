"""Problem 2: sum of the even Fibonacci numbers not exceeding four million."""


def solve(limit: int = 4_000_000) -> int:
    total = 0
    a, b = 1, 2
    while b <= limit:
        if b % 2 == 0:
            total += b
        a, b = b, a + b
    return total
