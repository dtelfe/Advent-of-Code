from cmath import e

import pyperclip
import re
from aoc import read, time_solution

DAY = 11
def read_first(eq, reg, c=0):
    item = list(map(int, re.findall(reg, eq)))
    return item[0] + c if item else None

def simulate(data, acc):
    for line in data:
        eq = line.split(" = ")[1]
        add = read_first(eq, r"acc \+ (-?\d+)")
        sub = read_first(eq, r"(-?\d+) - acc")
        lt = read_first(eq, r"if acc < (-?\d+)")
        gt = read_first(eq, r"if acc > (-?\d+)")

        if lt and acc >= lt:
            continue

        if gt and acc <= gt:
            continue

        if add:
            acc += add
        if sub:
            acc = sub - acc
    return acc


def back_simulate_range(data, result):
    values = [(result, result)]
    for line in data[::-1]:
        eq = line.split(" = ")[1]
        add = read_first(eq, r"acc \+ (-?\d+)")
        sub = read_first(eq, r"(-?\d+) - acc")
        le = read_first(eq, r"if acc < (-?\d+)", c=-1)
        ge = read_first(eq, r"if acc > (-?\d+)", c=1)

        n_values = set()
        for low, high in values:
            if add:
                prev_low = low - add
                prev_high = high - add
            if sub:
                prev_low = sub - high
                prev_high = sub - low

            if le is not None:
                # print((prev_low, prev_high), "->", (low, high), f"if <= {le}")
                if prev_high <= le:
                    n_values.add((prev_low, prev_high))
                elif prev_low <= le < prev_high:
                    n_values.add((prev_low, le))

                # print((low, high), "->", (low, high), f"if > {le}")
                if low > le:
                    n_values.add((low, high))
                elif low <= le < high:
                    n_values.add((le+1, high))

            elif ge is not None:
                # print((prev_low, prev_high), "->", (low, high), f"if >= {ge}")
                if prev_low >= ge:
                    n_values.add((prev_low, prev_high))
                elif prev_low < ge <= prev_high:
                    n_values.add((ge, prev_high))

                # print((low, high), "->", (low, high), f"if < {ge}")
                if high < ge:
                    n_values.add((low, high))
                elif low < ge <= high:
                    n_values.add((low, ge-1))
            else:
                n_values.add((prev_low, prev_high))
        n_values = regroup(n_values)


        values = n_values
    return sum(b-a+1 for a, b in values)


def regroup(values):
    values = sorted(values)
    groups = []
    p_start, p_end = values[0]

    for start, end in values[1:]:
        if start <= p_end + 1:
            p_end = max(p_end, end)
        else:
            groups.append((p_start, p_end))
            p_start, p_end = start, end
    groups.append((p_start, p_end))

    return groups

# @time_solution
def part_1(file_id):
    data = read(DAY, file_id)
    return simulate(data, 2026)


# @time_solution
def part_2(file_id):
    data = read(DAY, file_id)
    return back_simulate_range(data, 2026)


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 3545
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == 40
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
