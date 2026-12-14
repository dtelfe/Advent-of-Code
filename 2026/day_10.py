from collections import deque
import heapq
import pyperclip
from aoc import read, time_solution, DIRS4

DAY = 10

def split_grids(data):
    grids = []
    grid = []
    for line in data:
        if line == "":
            grids.append({(y, x): v for y, row in enumerate(grid) for x, v in enumerate(row)})
            grid = []
        else:
            grid.append(line)
    return grids


def bfs(grid, start, exit=""):
    seen = {start: 0}
    queue = deque([(start, 0)])
    if exit and grid[start] == exit:
        return 0
    while queue:
        at, d = queue.popleft()
        for dir_ in DIRS4:
            next_ = tuple(a + b for a, b in zip(at, dir_))
            if next_ in seen:
                continue
            if grid[next_] == "#":
                continue
            if exit and grid[next_] == exit:
                return d + 1

            queue.append((next_, d+1))
            seen[next_] = d+1

    assert not exit
    return seen


# @time_solution
def part_1(file_id):
    data = read(DAY, file_id, remove_blanks=False)
    grids = split_grids(data)
    result = 1
    for grid in grids:
        starts = {k for k, v in grid.items() if v == "@"}
        result *= sum(bfs(grid, start, exit="S") for start in starts)
    return result


def multi_bfs(grid, starts, min_dists_rem):
    ends = {k for k, v in grid.items() if v == "S"}
    seen = {starts: 0}
    queue = [(0, starts, 0)]
    heapq.heapify(queue)
    shortest = None

    while queue:
        _score, ats, d = heapq.heappop(queue)

        if d > seen[ats]:
            continue

        if shortest and d + max(min_dists_rem[(y, x)] for y, x in ats)>= shortest:
            continue

        for dir_ in DIRS4:
            nexts = []
            for at in ats:
                next_ = tuple(a + b for a, b in zip(at, dir_))
                if grid[next_] == "#":
                    next_ = at
                nexts.append(next_)
            nexts = tuple(nexts)
            if nexts in seen and seen[nexts] <= d + 1:
                continue

            if all(pt in ends for pt in nexts):
                shortest = d + 1 if shortest is None else min(shortest, d+1)
                continue

            score = max(min_dists_rem[pt] for pt in nexts)
            heapq.heappush(queue, (score + d + 1, nexts, d+1))
            seen[nexts] = d + 1
    return shortest


# @time_solution
def part_2(file_id):
    data = read(DAY, file_id, remove_blanks=False)
    grids = split_grids(data)
    result = 1
    for grid in grids:
        starts = tuple(k for k, v in grid.items() if v == "@")
        ends = tuple(k for k, v in grid.items() if v == "S")
        min_dists_rem = {}
        for pt in ends:
            min_dists_rem |= bfs(grid, pt)
        result *= multi_bfs(grid, starts, min_dists_rem)
    return result


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 48384
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == 21 * 16 * 34
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
