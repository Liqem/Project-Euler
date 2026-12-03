"""Problem 5: smallest number divisible by every integer from 1 to 20."""

from math import lcm


def solve(n: int = 20) -> int:
    return lcm(*range(1, n + 1))
