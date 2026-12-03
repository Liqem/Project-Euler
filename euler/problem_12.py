"""Problem 12: first triangle number with over five hundred divisors."""


def divisor_count(n: int) -> int:
    """Number of divisors of n, from its prime factorisation."""
    count = 1
    p = 2
    while p * p <= n:
        exponent = 0
        while n % p == 0:
            n //= p
            exponent += 1
        count *= exponent + 1
        p += 1
    if n > 1:
        count *= 2
    return count


def solve(divisors: int = 500) -> int:
    k, triangle = 1, 1
    while divisor_count(triangle) <= divisors:
        k += 1
        triangle += k
    return triangle
