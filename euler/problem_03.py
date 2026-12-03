"""Problem 3: largest prime factor of 600851475143."""


def solve(n: int = 600_851_475_143) -> int:
    i = 2
    while i * i <= n:
        if n % i:
            i += 1
        else:
            n //= i
    return n
