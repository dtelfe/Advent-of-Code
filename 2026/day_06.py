import pyperclip
import re
from collections import deque
from aoc import read, time_solution, DIRS4

DAY = 6

def expand_connections(data):
    connections = {}
    for line in data:
        head, *others = map(int, re.findall(r"\d+", line))
        connections[head] = connections.get(head, []) + others
        for node in others:
            connections[node] = connections.get(node, []) + [head]
    return connections

# @time_solution
def part_1(file_id):
    data = read(DAY, file_id)
    connections = expand_connections(data)

    # Walk in from edge - last node met is the middle.
    seen = {node for node, neighbours in connections.items() if len(neighbours) <= 3}
    queue = deque(seen)
    while queue:
        node = queue.popleft()
        for next_node in connections[node]:
            if next_node in seen:
                continue
            queue.append(next_node)
            seen.add(next_node)
    return node


def find_edge_from(connections, corner):
    corners = {node for node, neighbours in connections.items() if len(neighbours) == 2}
    edges = {node for node, neighbours in connections.items() if len(neighbours) <= 3}

    seen = {corner: [corner]}
    queue = deque([corner])
    while queue:
        at = queue.popleft()
        for node in connections[at]:
            if node not in edges or node in seen:
                continue
            seen[node] = seen[at] + [node]
            if node not in corners:
                queue.append(node)
    end_corner = next(c for c in seen if c in corners and c != corner)
    return seen[end_corner]

def construct_relative_coords(connections, edge, edge_dir):
    perpen_dir = tuple(1 * (not d) for d in edge_dir)
    coords = {value: tuple(d * i for d in edge_dir) for i, value in enumerate(edge)}
    queue = deque(coords)
    while queue:
        at = queue.popleft()
        for n in connections[at]:
            if n in coords:
                continue
            queue.append(n)
            coords[n] = tuple(a + b for a, b in zip(coords[at], perpen_dir))
    return coords

# @time_solution
def part_2(file_id):
    if "test" in file_id:
        key_node = 7
        expected_nodes = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
    else:
        key_node = 2026
        expected_nodes = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

    data = read(DAY, file_id)
    connections = expand_connections(data)

    corners = {node for node, neighbours in connections.items() if len(neighbours) == 2}
    for corner in corners:
        first_edge = find_edge_from(connections, corner)
        for dir_ in [(1, 0), (0, 1)]:
            coords = construct_relative_coords(connections, first_edge, dir_)

            # Rebase to one known coord and check if others hold.
            dy, dx = (a - b for a, b in zip(expected_nodes[1], coords[1]))
            coords = {c: (y + dy, x + dx) for c, (y, x) in coords.items()}

            if any(coords[k] != value for k, value in expected_nodes.items()):
                continue
            return ",".join(str(x) for x in coords[key_node])
    return ""


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 6
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == "12,22"
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
