from collections import deque
from copy import deepcopy

import pyperclip
from aoc import read, time_solution, DIRS4

DAY = 12

def prepare_rooms(data):
    rooms = {}
    splits = [i for i, line in enumerate(data) if "Room" in line] + [len(data)]
    for start, end in zip(splits, splits[1:]):
        info = data[start: end]
        room = info[0].split(" ")[1].replace(":", "").replace('"', "")
        gaps = [i for i, row in enumerate(info) if row == ""]

        a, b, c, *_d = gaps
        recursive = info[a+1:b]
        mundane = info[b+1:c]

        recursive = [list(row) for row in recursive]
        mundane = [list(row) for row in mundane]
        rooms[room] = (recursive, mundane)
    return rooms

def bfs_mundane(grid, dir_):
    H = len(grid)
    W = len(grid[0])
    # Started more general but all grids only transition at centre points.
    dir_map = {"left": (H//2, 0), "right": (H//2, W-1), "up": (0, W//2), "down": (H-1, W//2)}
    i_dir_map = {v: k for k, v in dir_map.items()}

    start = dir_map[dir_]
    seen = {start: 0}
    ends = list(dir_map.values())

    queue = deque([(start, 0)])
    exits = {}
    while queue:
        at, d = queue.popleft()
        for direction in DIRS4:
            next_ = tuple(a + b for a, b in zip(at, direction))
            ny, nx = next_
            if not (0 <= ny < H) or not (0 <= nx < W) or next_ in seen or grid[ny][nx] != ".":
                continue

            seen[next_] = d + 1
            if next_ in ends:
                exits[i_dir_map[next_]] = d + 1
                continue
            queue.append((next_, d+1))
    return exits

def bfs_recursive(grid, dir_, mundane_jumps):
    H = len(grid)
    W = len(grid[0])

    dir_map = {"left": (H//2, 0), "right": (H//2, W-1), "up": (0, W//2), "down": (H-1, W//2)}
    delta_map = {"left": (0, -1), "right": (0, 1), "up": (-1, 0), "down": (1, 0)}
    trans_dir = {"left": "right", "right": "left", "up": "down", "down": "up"}
    ends = list(dir_map.values())

    start = y, x = dir_map[dir_]
    seen = {start: 0}
    at = grid[y][x]

    queue = deque([(start, dir_, 0)])
    exits = {}
    while queue:
        at, dir_, cost = queue.popleft()
        y, x = at
        ltr = grid[y][x]
        for move_dir, addn_cost in mundane_jumps[ltr][dir_].items():
            dy, dx = delta_map[move_dir]
            side = trans_dir[move_dir]
            ny, nx = y + dy, x + dx
            next_ = (ny, nx)
            next_cost = cost + addn_cost + 1
            if (next_, side) in seen and seen[(next_, side)] >= cost + addn_cost:
                continue
            seen[(next_, side)] = next_cost

            if not (0 <= ny < H) or not (0 <= nx < W):
                fy = ny % H
                fx = nx % H
                assert (fy, fx) in ends
                exits[move_dir] = cost + addn_cost
                continue
            queue.append((next_, side, next_cost))

    return exits


# @time_solution
def part_1(file_id, expansions=8):
    data = read(DAY, file_id, remove_blanks=False)
    rooms = prepare_rooms(data)

    assert len(rooms["T"][0]) == len(rooms["T"][1])
    assert len(rooms["T"][0][0]) == len(rooms["T"][1][0])

    mundane_jumps = {}
    for in_room, (_recursive, mundane) in rooms.items():
        mundane_jumps[in_room] = {start: bfs_mundane(mundane, start) for start in ["left", "right", "up", "down"]}

    last_jumps = deepcopy(mundane_jumps)
    # Base case without expansion requires mundane and recursive map. Add one recursion for this.
    for _ in range(expansions + 1):
        recursive_jumps = {}
        for in_room, (recursive, _mundane) in rooms.items():
            recursive_jumps[in_room] = {start: bfs_recursive(recursive, start, last_jumps) for start in ["left", "right", "up", "down"]}
        last_jumps = deepcopy(recursive_jumps)

    return recursive_jumps["T"]["left"]["right"]


# @time_solution
def part_2(file_id):
    return "n/a"


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1_0 = part_1("test", expansions=0)
    print(f"Solution to part 1 testcase (expansions=0): {test_p1_0}")
    assert test_p1_0 == 40
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 19472200
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)
