from math import prod
from collections import Counter

def timer(func):
    def inner():
        from time import time

        start = time()

        result = func()

        end = time()
        print(f"{end - start:.4f} seconden")
        return result
    return inner


def get_top_n(numbers: dict[int, list[str]], n: int, reverse_order: bool = False) -> list[int]:
    top_identifiers = []
    for key, value in dict(sorted(numbers.items(), reverse=reverse_order)).items():
        top_identifiers += value
        if len(top_identifiers) > 3:
            break
    return [int(number) for number in top_identifiers[:3]]



@timer
def main():
    filepath = "input/01.txt"
    with open(filepath) as file:

        identifiers: dict[int, int] = dict()
        identifier_counts = dict({1: []})

        for line in file:
            identifier = line.strip()

            if identifier not in identifiers:
                identifiers[identifier] = 1

                identifier_counts[1].append(identifier)

            else:
                old_count = identifiers[identifier]
                new_count = old_count + 1

                if new_count not in identifier_counts:
                    identifier_counts[new_count] = []

                identifier_counts[old_count].remove(identifier)
                identifier_counts[new_count].append(identifier)

                identifiers[identifier] += 1

        top_identifiers = get_top_n(identifier_counts, 3, True)
        bottom_identifiers = get_top_n(identifier_counts, 3)

        print(f"result 1: {prod(top_identifiers)}")
        print(f"result 2: {prod(bottom_identifiers)}")

main()