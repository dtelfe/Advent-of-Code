import pyperclip
from aoc import read, time_solution

DAY = 3


# @time_solution
def part_1(file_id):
    data = read(DAY, file_id, split_lines=True)
    points = {(y, x) for y, row in enumerate(data) for x, v in enumerate(row) if v == "#"}

    squares = 0
    for y, x in points:
        delta_side = {xa - x for ya, xa in points if ya == y and xa > x}
        squares += sum(1 for d in delta_side if (y + d, x) in points and (y + d, x + d) in points)

    return squares


# @time_solution
def part_2(file_id):
    data = read(DAY, file_id, split_lines=True)
    points = {(y, x) for y, row in enumerate(data) for x, v in enumerate(row) if v == "#"}

    squares = 0
    for y, x in points:
        delta_side = {(ya - y, xa - x) for ya, xa in points if ya <= y and xa > x}
        squares += sum(1 for dy, dx in delta_side if (y + dx, x - dy) in points and (y + dy + dx, x + dx - dy) in points)

    return squares


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 1
    test_p1_2 = part_1("test_2")
    print(f"Solution to part 1 testcase 2: {test_p1_2}")
    assert test_p1_2 == 30
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == 5
    test_p2_3 = part_2("test_3")
    print(f"Solution to part 2 testcase 3: {test_p2_3}")
    assert test_p2_3 == 196
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
