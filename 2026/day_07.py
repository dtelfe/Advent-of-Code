import re
import pyperclip
from aoc import read, time_solution

DAY = 7


# @time_solution
def part_1(file_id):
    data = read(DAY, file_id)
    locations = {}
    n = -1
    while len(locations) != n:
        n = len(locations)
        for line in data:
            if "is at" in line:
                loc, *_ = line.split(" ")
                y, x = map(int, re.findall(r"[-]?\d+", line))
                locations[loc] = (y, x)
            elif "between" in line:
                loc_1, _, _, loc_2, _, loc_3 = line.split(" ")
                if loc_2 not in locations or loc_3 not in locations:
                    continue
                y1, x1 = locations[loc_2]
                y2, x2 = locations[loc_3]
                locations[loc_1] = ((y1 + y2) // 2, (x1 + x2) //2)
            else:
                loc_1, *_, loc_2 = line.split(" ")
                dy, dx = map(int, re.findall(r"[-]?\d+", line))
                if loc_2 not in locations:
                    continue
                y, x = locations[loc_2]
                locations[loc_1] = (y + dy, x + dx)
    return ",".join(map(str, locations["SHOVEL"]))


# @time_solution
def part_2(file_id):
    data = sorted(read(DAY, file_id))
    goal = "SHOVEL" if "test" in file_id else "X"

    locations = {}
    places = set()
    rules = []
    for line in data:
        if "is at" in line:
            loc, *_ = line.split(" ")
            y, x = map(int, re.findall(r"[-]?\d+", line))
            locations[loc] = (y, x)
            places.add(loc)
        elif "between" in line:
            loc_1, _, _, loc_2, _, loc_3 = line.split(" ")
            rules.append((loc_1, loc_2, loc_3))
            places |= {loc_1, loc_2, loc_3}
        else:
            loc_1, *_, loc_2 = line.split(" ")
            dy, dx = map(int, re.findall(r"[-]?\d+", line))
            rules.append((loc_1, loc_2, dy, dx))
            places |= {loc_1, loc_2}

    places = sorted(places)
    locations = dict(sorted(locations.items()))
    rules = sorted(rules)

    A = []
    B = []
    for place, res in locations.items():
        A.append([1 if place == p else 0 for p in places])
        B.append(res)

    for rule in rules:
        if len(rule) == 3:
            a, b, c = rule
            eq_map = {a: -1, b: 0.5, c: 0.5}
            A.append([eq_map.get(p, 0) for p in places])
            B.append((0, 0))
        elif len(rule) == 4:
            a, b, dy, dx = rule
            eq_map = {a: 1, b: -1}
            A.append([eq_map.get(p, 0) for p in places])
            B.append((dy, dx))

    A, B = row_reduce(A, B)

    for j, row in enumerate(A):
        if sum(abs(a) for a in row) == 1 and row.count(1) == 1:
            i = row.index(1)
            if places[i] == goal:
                return ",".join(map(str, map(int, B[j])))
    return "?,?"

# From 2025 Day 10 and adapted for 2d b
def row_reduce(A, b):
    k_col = 0
    k_row = 0
    C = [a + list(bb) for a, bb in zip(A, b)]
    n_rows, n_cols = len(C), len(C[0])
    while k_row < n_rows and k_col < n_cols - 1:
        print(k_row, n_rows, end="\r")
        max_value = max(abs(C[r][k_col]) for r in range(k_row, n_rows))
        pivot_index = next(r for r in range(k_row, n_rows) if abs(C[r][k_col]) == max_value)

        if C[pivot_index][k_col] == 0:
            k_col += 1
            continue

        C[k_row], C[pivot_index] = C[pivot_index], C[k_row]
        C[k_row] = [v / C[k_row][k_col] for v in C[k_row]]

        for i in range(k_row + 1, n_rows):
            C[i] = [v - C[i][k_col] * k for v, k in zip(C[i], C[k_row])]

        k_row += 1
        k_col += 1

    A = [row[:-2] for row in C]
    b = [row[-2:] for row in C]
    return A, b

if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == "10185,13797"
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == "10185,13797"
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
