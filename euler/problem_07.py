"""Problem 7: the 10,001st prime number."""


def solve(n: int = 10_001) -> int:
    primes = [2]
    candidate = 3
    while len(primes) < n:
        is_prime = True
        # Only primes up to the square root are needed to rule a candidate out.
        for p in primes:
            if p * p > candidate:
                break
            if candidate % p == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(candidate)
        candidate += 2
    return primes[n - 1]
