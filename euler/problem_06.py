"""Problem 6: difference between the square of the sum and the sum of the squares of 1..100."""


def solve(n: int = 100) -> int:
    square_of_sum = sum(range(1, n + 1)) ** 2
    sum_of_squares = sum(i * i for i in range(1, n + 1))
    return square_of_sum - sum_of_squares
