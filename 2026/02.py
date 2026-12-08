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

@timer
def main():
    filepath = f"input/{get_puzzle_number()}.txt"
    with open(filepath) as file:
        program = file.read().strip()
        program = 'r' + program

    pattern = 'roygbv'

    distances = get_travel_distances(pattern)

    total_distance = 0
    for index, waypoint in enumerate(program):
        next_waypoint = index + 1
        if next_waypoint > len(program) - 1:
            break

        move = waypoint + program[next_waypoint]
        total_distance += distances[move]

    print(f"result 1 = {total_distance}")

main()