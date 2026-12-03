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
    number_count = {}
    for number in numbers:
        if number not in number_count:
            number_count[number] = 1
        else:
            number_count[number] += 1

    print(number_count)


    sorted_high_low_dict = sorted(number_count.items(), key=lambda p: (p[1], p[0]), reverse=True)
    sorted_low_high_dict = sorted(number_count.items(), key=lambda p: (p[1], p[0]), reverse=False)



    highest_id_count = sorted_high_low_dict[0][0] * sorted_high_low_dict[1][0] * sorted_high_low_dict[2][0]
    print(highest_id_count)
    lowest_id_count = sorted_low_high_dict[0][0] * sorted_low_high_dict[1][0] * sorted_low_high_dict[2][0]
    print(lowest_id_count)


