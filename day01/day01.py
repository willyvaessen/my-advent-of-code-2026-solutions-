"""Day 01 — voorbeeld van een correcte import uit aoc_utils.

Draai met de venv-python, vanuit de repo-root:
    .venv/bin/python day01/day01.py
of vanuit de dag-map zelf:
    cd day01 && ../.venv/bin/python day01.py
"""

from aoc_utils import read_ints  # of: from aoc_utils.input import read_ints

numbers = read_ints(1)  # leest automatisch day01/day01-input.txt

if __name__ == "__main__":
    print(f"{len(numbers)} getallen gelezen; eerste: {numbers[0]}, laatste: {numbers[-1]}")
