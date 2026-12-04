import pyperclip
from aoc import read, time_solution

DAY = 4

def len_shortest_sequence(barcode):
    for n in range(1, len(barcode) + 1):
        if all(len(set(barcode[r::n]) - {"?"}) <= 1 for r in range(n + 1)):
            return n
    assert False


# @time_solution
def part_1(file_id):
    barcodes = read(DAY, file_id)
    return sum(len_shortest_sequence(barcode) for barcode in barcodes)


# @time_solution
def part_2(file_id):
    barcode = "".join(read(DAY, file_id))
    return len_shortest_sequence(barcode)


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 16
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print()
    test_p2 = part_2("test_2")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == 16
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
