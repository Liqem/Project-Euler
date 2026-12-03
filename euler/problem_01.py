"""Problem 1: sum of the multiples of 3 or 5 below 1000."""


def solve(limit: int = 1000) -> int:
    return sum(i for i in range(1, limit) if i % 3 == 0 or i % 5 == 0)
