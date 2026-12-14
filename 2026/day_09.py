import pyperclip
from collections import deque
from aoc import read, time_solution, DIRS4

DAY = 9
COSTS = {".": 0, "#": 0, "|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}

TURNS = {
    "-": {a: a for a in [(0, 1), (0, -1)]},
    "|": {a: a for a in [(1, 0), (-1, 0)]},
    "7": {(0, 1): (1, 0), (-1, 0): (0, -1)},
    "L": {(1, 0): (0, 1), (0, -1): (-1, 0)},
    "J": {(1, 0): (0, -1), (0, 1): (-1, 0)},
    "F": {(-1, 0): (0, 1), (0, -1): (1, 0)},
}


def determine_possible(data, y, x):
    possible = {"-", "|", "F", "7", "L", "J"}

    above =  data.get((y-1, x), "#")
    below =  data.get((y+1, x), "#")
    left = data.get((y, x-1), "#")
    right = data.get((y, x+1), "#")

    if above in ["-", "L", "J", "#"]:
        possible -= {"|", "L", "J"}
    elif above != ".":
        possible -= {"-", "F", "7"}

    if below in ["-", "F", "7", "#"]:
        possible -= {"|", "F", "7"}
    elif below != ".":
        possible -= {"-", "L", "J"}

    if right in ["|", "L", "F", "#"]:
        possible -= {"-", "F", "L"}
    elif right != ".":
        possible -= {"|", "J", "7"}

    if left in ["|", "J", "7", "#"]:
        possible -= {"-", "J", "7"}
    elif left != ".":
        possible -= {"|", "F", "L"}
    return possible


def fill(data):
    while True:
        fill_options = {(y, x): determine_possible(data, y, x) for (y, x), value in data.items() if value == "."}
        replacements = {coord: next(iter(opts)) for coord, opts in fill_options.items() if len(opts) == 1}
        if not replacements:
            break

        data |= replacements
    return data


def pprint(data):
    H = max(c[0] for c in data) + 1
    W = max(c[1] for c in data) + 1
    for y in range(H):
        r = "".join(data[(y, x)] for x in range(W))
        print(r)


# @time_solution
def part_1(file_id):
    data = read(DAY, file_id, split_lines=True)
    data = {(y, x): value for y, row in enumerate(data) for x, value in enumerate(row)}
    data = fill(data)
    return sum(COSTS[value] * (1 + y + x * 1000) for (y, x), value in data.items())


# @time_solution
def part_2(file_id):
    data = read(DAY, file_id, split_lines=True)
    data = {(y, x): value for y, row in enumerate(data) for x, value in enumerate(row)}
    data = fill(data)
    while True:
        segments = make_segments(data)
        options = {coord: determine_possible(data, *coord) for coord, value in data.items() if value == "."}
        for coord, choices in options.items():
            valid = set()
            for choice in choices:
                loop, complete = makes_loop(data, segments, coord, choice)
                if not loop or (loop and complete):
                    valid.add(choice)
            options[coord] = valid

        edited = False
        for coord, choice in options.items():
            if len(choice) == 1:
                value = next(iter(choice))
                data[coord] = value
                edited=True

        data = fill(data)
        if not edited:
            break

    assert list(data.values()).count(".") == 0
    return sum(COSTS[value] * (1 + y + x * 1000) for (y, x), value in data.items())


def makes_loop(data, segments, coord, value):
    # Check that when a point is added, it wont make a direct loop with the 2 connected points.
    data[coord] = value

    nbs = {tuple(a + b for a, b in zip(coord, dir_)) for dir_ in list(TURNS[value].values())}
    data[coord] = "."
    if any(nbs.intersection(seg) == nbs for seg in segments):
        return True, len(segments) == 1
    return False, False


def make_segments(data):
    points = set(pt for pt, v in data.items() if v not in [".", "#"])
    segments = []
    while points:
        start = points.pop()
        queue = deque([start])
        seen = {start}
        while queue:
            at = queue.popleft()
            v = data[at]
            if v == ".":
                continue

            moves = TURNS[v].values()
            for move in moves:
                next_ = tuple(a + b for a, b in zip(at, move))
                if next_ in seen or next_ not in data:
                    continue
                queue.append(next_)
                seen.add(next_)
        segments.append(seen)
        points -= seen
    return segments


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 290521
    test_p1_2 = part_1("test_2")
    print(f"Solution to part 1 testcase 2: {test_p1_2}")
    assert test_p1_2 == 50104
    test_p1_3 = part_1("test_3")
    print(f"Solution to part 1 testcase 3: {test_p1_3}")
    assert test_p1_3 == 1853455
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == 662985
    test_p2_2 = part_2("test_2")
    print(f"Solution to part 2 testcase 2: {test_p2_2}")
    assert test_p2_2 == 50104
    test_p2_3 = part_2("test_3")
    print(f"Solution to part 2 testcase 3: {test_p2_3}")
    assert test_p2_3 == 2663193
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
