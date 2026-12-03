"""Problem 4: largest palindrome made from the product of two 3-digit numbers."""


def solve(digits: int = 3) -> int:
    low, high = 10 ** (digits - 1), 10**digits - 1
    best = 0
    for a in range(high, low - 1, -1):
        if a * high <= best:  # no larger product is possible from here on
            break
        for b in range(high, a - 1, -1):
            product = a * b
            if product <= best:
                break
            text = str(product)
            if text == text[::-1]:
                best = product
    return best
