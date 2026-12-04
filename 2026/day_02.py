import pyperclip
from aoc import read, time_solution

DAY = 2

WAYPOINTS = [*"roygbv"]
N = len(WAYPOINTS)

def get_distance(program):
    d = 0
    for colour in program:
        d += 1
        while colour != WAYPOINTS[d % N]:
            d += 1
    return d

# @time_solution
def part_1(file_id):
    program = read(DAY, file_id, single_line=True)
    return get_distance(program)


# @time_solution
def part_2(file_id):
    initial_program = read(DAY, file_id, single_line=True)
    ranking = WAYPOINTS[:1] + WAYPOINTS[1:][::-1]
    program = sorted(initial_program, key=ranking.index)
    return get_distance(program)



if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == 11
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test_2")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == 32
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
