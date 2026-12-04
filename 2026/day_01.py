import pyperclip
from math import prod
from aoc import read, time_solution

DAY = 1

# @time_solution
def part_1(file_id):
    data = read(DAY, file_id, as_int=True)
    counts = {id_: data.count(id_) for id_ in set(data)}
    ranked_ids = [id_ for id_, _c in sorted(counts.items(), key=lambda item: item[1])]
    return prod(ranked_ids[-3:])


# @time_solution
def part_2(file_id):
    data = read(DAY, file_id, as_int=True)
    counts = {id_: data.count(id_) for id_ in set(data)}
    ranked_ids = [id_ for id_, _c in sorted(counts.items(), key=lambda item: item[1])]
    return prod(ranked_ids[:3])


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 186276
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == 193050
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
