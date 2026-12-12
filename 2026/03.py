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


def get_current_row(horizontal_length, current_position):
    return int((current_position - (current_position % horizontal_length)) / horizontal_length)

def print_square(vertical_length: int, horizontal_length, positions: list[int]):
    print("\n")
    print(f"Square of {positions}")
    for y in range(vertical_length):
        line = ''
        for x in range(horizontal_length):
            if (y * horizontal_length) + x in positions:
                line += '#'
            else:
                line += '.'
        print(line)
    print("\n")

@timer
def main():
    filepath = f"input/{get_puzzle_number()}.txt"
    with open(filepath) as file:
        forest_map = file.read().strip()

    horizontal_length = len(forest_map[:forest_map.index("\n")])

    vertical_lenght = forest_map.count("\n") + 1

    flat_forest_map = forest_map.replace("\n", "")
    tree_positions = [int(position) for position, ch in enumerate(flat_forest_map) if ch == '#']
    
    end_of_the_line_tree_positions = [(horizontal_length * row) - 1 for row in range(1, vertical_lenght + 1)]

    number_of_squares = 0
    number_of_rotated_squares = 0
    for tree_position in tree_positions:

        if tree_position in end_of_the_line_tree_positions:
            continue
        
        row_count = get_current_row(horizontal_length, tree_position)
        assert row_count == int((tree_position - (tree_position % horizontal_length)) / horizontal_length)

        possible_tree_positions = list(range(max(tree_position + 1, row_count * horizontal_length), (row_count + 1) * horizontal_length))
        real_tree_positions = [position for position in possible_tree_positions if position in tree_positions]

        for right_hand_tree_position in real_tree_positions:
            distance = right_hand_tree_position - tree_position

            left_bottom_tree_position = tree_position + (distance * horizontal_length)
            right_bottom_tree_position = left_bottom_tree_position + distance

            if all([position in tree_positions for position in [left_bottom_tree_position, right_bottom_tree_position]]):
                number_of_squares += 1


        possible_rotated_tree_positions = []
        for row_number in range(1, vertical_lenght - row_count):
            smaller_than = (row_count * horizontal_length) + (horizontal_length * (row_number + 1))
            greater_than = tree_position + (horizontal_length * row_number) + 1

            for number in range(greater_than, smaller_than):
                if number in tree_positions:
                    possible_rotated_tree_positions.append(number)

        for right_hand_tree_position in possible_rotated_tree_positions:
            vertical_distance = get_current_row(horizontal_length, right_hand_tree_position) - row_count
            horizontal_distance = right_hand_tree_position - tree_position - (vertical_distance * horizontal_length)

            left_bottom_tree_position = tree_position - vertical_distance + (horizontal_distance * horizontal_length)

            if get_current_row(horizontal_length, tree_position) + horizontal_distance != get_current_row(horizontal_length, left_bottom_tree_position):
                continue

            right_bottom_tree_position = right_hand_tree_position - vertical_distance + (horizontal_distance * horizontal_length)

            if get_current_row(horizontal_length, left_bottom_tree_position) == get_current_row(horizontal_length, right_bottom_tree_position):
                continue 

            if all([position in tree_positions for position in [left_bottom_tree_position, right_bottom_tree_position]]):
                number_of_rotated_squares += 1

    print(f"\n number of squares = {number_of_squares}")
    print(f"\n number of rotated squares = {number_of_rotated_squares}")

main()