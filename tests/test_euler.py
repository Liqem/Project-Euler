import importlib

import pytest

from euler.problem_04 import solve as largest_palindrome
from euler.problem_12 import divisor_count
from euler.problem_18 import max_path_sum

# Accepted answers from projecteuler.net
ANSWERS = {
    1: 233168,
    2: 4613732,
    3: 6857,
    4: 906609,
    5: 232792560,
    6: 25164150,
    7: 104743,
    8: 23514624000,
    9: 31875000,
    10: 142913828922,
    12: 76576500,
    18: 1074,
    25: 4782,
}


@pytest.mark.parametrize("number, expected", ANSWERS.items())
def test_problem_answer(number, expected):
    module = importlib.import_module(f"euler.problem_{number:02d}")
    assert module.solve() == expected


def test_problem_1_example_from_statement():
    from euler.problem_01 import solve

    assert solve(10) == 23


def test_problem_4_two_digit_example_from_statement():
    assert largest_palindrome(2) == 9009


def test_problem_18_small_triangle_from_statement():
    assert max_path_sum([[3], [7, 4], [2, 4, 6], [8, 5, 9, 3]]) == 23


@pytest.mark.parametrize("n, count", [(1, 1), (28, 6), (97, 2), (36, 9)])
def test_divisor_count(n, count):
    assert divisor_count(n) == count
