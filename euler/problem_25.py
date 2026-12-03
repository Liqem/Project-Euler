"""Problem 25: index of the first Fibonacci term with 1000 digits."""


def solve(digits: int = 1000) -> int:
    threshold = 10 ** (digits - 1)
    a, b, index = 1, 1, 2
    while b < threshold:
        a, b = b, a + b
        index += 1
    return index
