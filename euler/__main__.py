"""Run one or all solutions:  python -m euler [problem numbers]"""

import importlib
import pkgutil
import sys
import time

import euler


def available() -> list[int]:
    return sorted(
        int(m.name.split("_")[1])
        for m in pkgutil.iter_modules(euler.__path__)
        if m.name.startswith("problem_")
    )


def main(argv: list[str]) -> None:
    numbers = [int(a) for a in argv] or available()
    for n in numbers:
        module = importlib.import_module(f"euler.problem_{n:02d}")
        start = time.perf_counter()
        answer = module.solve()
        print(f"Problem {n:>2}: {answer}  ({time.perf_counter() - start:.3f}s)")


if __name__ == "__main__":
    main(sys.argv[1:])
