"""Problem 9: the product abc of the Pythagorean triplet with a + b + c = 1000."""


def solve(total: int = 1000) -> int:
    for a in range(1, total // 3):
        for b in range(a + 1, total // 2):
            c = total - a - b
            if a * a + b * b == c * c:
                return a * b * c
    raise ValueError("no triplet found")
