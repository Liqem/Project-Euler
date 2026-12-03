"""Problem 10: sum of all primes below two million (sieve of Eratosthenes)."""


def solve(limit: int = 2_000_000) -> int:
    sieve = bytearray([1]) * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytearray(len(range(i * i, limit, i)))
    return sum(i for i, is_prime in enumerate(sieve) if is_prime)
