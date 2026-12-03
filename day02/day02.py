from operator import indexOf

from aoc_utils import read_lines, read_text



instruction1: str = "obbvb"
instruction2: str = "roygbv"
instruction3: str = "vbgyor"
instruction4: str = "vvvvvv"

instruction = read_text(2)

def main():
    print(f"Total distance for part 1 is {calculate_total_distance(instruction)}")
    new_instructions = rearrange_instructions(instruction)
    print(f"Total distance for part 2 is {calculate_total_distance(new_instructions)}")

    # solve_part_1("rvvvbg")

def calculate_total_distance(instruction: str):
    pattern: str = "roygbv"
    current_waypoint: str = 'r'

    total_travel_distance = 0
    for step in instruction:
        # current_waypoint = None
        # print(f"Going from {current_waypoint} to waypoint - {step} -")
        distance = get_travel_distance(pattern, current_waypoint, step)
        total_travel_distance += distance
        current_waypoint = step



    # print(f"Total travel distance for calculated is  {total_travel_distance}")
    return total_travel_distance

def rearrange_instructions(instruction: str):
    rearranged_pattern = "rvbgyo"
    new_instruction_string = "".join(sorted(instruction, key=rearranged_pattern.index))
    print(f"The rearranged instruction string is {new_instruction_string}")
    return new_instruction_string


def get_travel_distance(pattern: str, starting_point: str, end_point: str) -> int:
    # print(f"Going from {starting_point} to {end_point} ")
    if starting_point == end_point:
        distance = len(pattern)
    else:
        distance = (indexOf(pattern, end_point) - indexOf(pattern, starting_point)) % len(pattern)
    # print(f"Distance is {distance}")
    return distance



if __name__ == "__main__":
    main()