from collections import deque

import pyperclip
import aoc

DAY = 5

def search(buttons, *, depth_limit=None, value_limit=None):
    seen = {0}
    queue = deque([(0, 0)])
    while queue:
        screen, depth = queue.popleft()

        for button in buttons:
            if button == "oct":
                value = oct(screen)[2:]
            elif button == "bksp":
                value = 0 if 0 <= screen <= 9 else str(screen)[:-1]
            elif "->" in button:
                value = str(screen).replace(*button.split("->"))
            elif "*" in button:
                value = screen * int(button[1:])
            elif "/" in button:
                value = screen // int(button[1:])
            elif screen == 0:
                value = button
            else:
                value = str(screen) + button

            value = int(value)
            if (value in seen) or (depth_limit and depth + 1 > depth_limit) or (value_limit and value > value_limit):
                continue

            seen.add(value)
            queue.append((value, depth+1))

    return sum(seen)

# @aoc.time_solution
def part_1(file_id):
    buttons = aoc.read(DAY, file_id)[0].replace("[", "").replace("]", "").split(" ")
    return search(buttons, depth_limit=3)


# @aoc.time_solution
def part_2(file_id):
    buttons = aoc.read(DAY, file_id)[0].replace("[", "").replace("]", "").split(" ")
    return search(buttons, value_limit=9999)


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 4268
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == 35332647
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
