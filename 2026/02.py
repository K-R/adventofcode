from math import prod
from collections import Counter
from pathlib import Path

def timer(func):
    def inner():
        from time import time

        start = time()

        result = func()

        end = time()
        print(f"{end - start:.4f} seconden")
        return result
    return inner

def get_puzzle_number() -> str:
    current_file = Path(__file__)
    return current_file.name.replace(current_file.suffix, "")

def get_travel_distances(pattern: str) -> dict[str, int]:
    distances = dict()
    for x, current_position in enumerate(pattern):
        for y, target in enumerate(pattern[x:] + pattern[:x]):
            distances[current_position + target] = len(pattern) if target == current_position else y
    return distances


def get_longest_program(program: str, pattern: str, distances: dict[str, int]) -> str:
    smallest_program = "".join([str(waypoint) * min(program.count(waypoint), 2) for waypoint in set(program)])
    
    new_program = ''
    unique_waypoints = set(list(program))
    current_point = 'r'

    for waypoint in smallest_program:
        possible_moves = []
        for uq_waypoint in unique_waypoints:
            double_entry_exists = True
            if current_point == uq_waypoint:
                double_entry_exists = smallest_program.count(current_point) == 2


            if new_program.count(uq_waypoint) < 2 and double_entry_exists:
                possible_moves.append(current_point + uq_waypoint)

        max_move = max({key: value for key, value in distances.items() if key in possible_moves}, key=distances.get)

        new_program += max_move[1:]
        current_point = max_move[1:]

    longest_program = ''
    for waypoint in new_program:
        if waypoint not in longest_program:
            longest_program += str(waypoint) * program.count(waypoint)

    return longest_program


@timer
def main():
    filepath = f"input/{get_puzzle_number()}.txt"
    with open(filepath) as file:
        program = file.read().strip()
        starting_waypoint = 'r'
        program = starting_waypoint + program

    pattern = 'roygbv'

    distances = get_travel_distances(pattern)

    # puzzle 2
    program = get_longest_program(program, pattern, distances)
    
    total_distance = 0
    for index, waypoint in enumerate(program):
        next_waypoint = index + 1
        if next_waypoint > len(program) - 1:
            break

        move = waypoint + program[next_waypoint]
        total_distance += distances[move]

    print(f"result = {total_distance}")

main()