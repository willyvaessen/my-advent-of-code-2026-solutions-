"""Kleine smoke test: python -m aoc_utils <year> <day>"""

import sys

from .input import read_ints


def main() -> None:
    if len(sys.argv) == 3:
        year, day = int(sys.argv[1]), int(sys.argv[2])
        data = read_ints(day, year)
        print(f"{len(data)} regels gelezen, eerste: {data[0]!r}, laatste: {data[-1]!r}")
    else:
        print("Gebruik: python -m aoc_utils <year> <day>")


if __name__ == "__main__":
    main()
