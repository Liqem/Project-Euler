# Project Euler

![CI](https://github.com/Liqem/Project-Euler/actions/workflows/ci.yml/badge.svg)

Python solutions to [Project Euler](https://projecteuler.net) problems 1 to 10, 12, 18 and 25. I started these in 2023 while learning Python and rewrote them in 2026 so that each one is correct, fast and tested.

## What changed in the rewrite

The originals were quick scripts. Some did not run (a missing colon, an unfinished triangle), one printed a wrong answer for Problem 10, and Problem 12 was too slow to finish. The rewrite keeps the same problems and the ideas that worked, and fixes the rest:

| Problem | Original | Now |
|---------|----------|-----|
| 4 | Stopped at the first palindrome it found, which is not the largest | Searches downward and prunes, so the first hit that beats the best is the answer |
| 5 | Hand-factored the answer | `math.lcm` over 1 to 20 |
| 7, 10 | Trial division by every earlier prime, and a wrong sum for 10 | Trial division only up to the square root (7), and a sieve of Eratosthenes (10, 0.07 s) |
| 12 | Counted divisors by testing every integer, so it never finished | Divisor count from prime factorisation (0.3 s) |
| 18 | Unfinished, did not parse | Bottom-up dynamic programming |

Each solution is a small module with a `solve()` function and a docstring stating the problem.

## Run

```bash
python -m euler          # all problems, with timings
python -m euler 12 25    # just some
```

## Test

```bash
pip install pytest ruff
pytest
ruff check . && ruff format --check .
```

The tests check every answer against the accepted result, plus the worked examples from the problem statements (the sum of multiples below 10, the two-digit palindrome, the four-row triangle) and the helper functions.

Project Euler asks people not to share solutions to problems beyond the first 100, so this repository only covers problems well inside that range.
