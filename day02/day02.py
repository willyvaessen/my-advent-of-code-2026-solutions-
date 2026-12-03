from operator import indexOf

from aoc_utils import read_lines, read_text


def main():
    pattern: str = "roygbv"
    current_waypoint: str = 'r'


    instruction1: str = "obbvb"
    instruction2: str = "roygbv"
    instruction3: str = "vbgyor"
    instruction4: str = "vvvvvv"

    instruction = read_text(2)
    print(instruction)
    print(len(instruction))
    # print(instruction1)

    # print(f"Starting point is {current_waypoint}")
    total_travel_distance = 0
    for step in instruction:
        # current_waypoint = None
        # print(f"Going from {current_waypoint} to waypoint - {step} -")
        distance = get_travel_distance(pattern, current_waypoint, step)
        total_travel_distance += distance
        current_waypoint = step



    print(f"Total travel distance is now {total_travel_distance}")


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