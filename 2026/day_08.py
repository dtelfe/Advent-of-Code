import pyperclip
from aoc import read, time_solution

DAY = 8


# @time_solution
def part_1(file_id):
    seed, start, length = [line.split(": ")[1] for line in read(DAY, file_id)]
    start = int(start) - 1
    length = int(length)
    seed = [*seed]

    n = 0
    while len(seed) < start + length:
        seed.extend([seed[j] for j in range(2*n, n-1, -1)])
        n += 1
    return "".join(seed[start: start+length])


def get_char(seed, position):
    seed_len = len(seed)
    if position < seed_len:
        return seed[position]

    additional_pos = position - seed_len

    # Want s * (s+1) // 2 > added_pos. Estimate using quadratic for intersection
    step = int((-1 + (8 * additional_pos) ** 0.5) / 2)
    while step * (step + 1) // 2 <= additional_pos:
        step += 1

    added_chars = (step - 1) * step // 2
    rem = additional_pos - added_chars
    idx = 2 * (step - 1) - rem
    return get_char(seed, idx)


# @time_solution
def part_2(file_id):
    seed, start, length = [line.split(": ")[1] for line in read(DAY, file_id)]
    start = int(start) - 1 + 100000000000000
    length = int(length)
    seed = [*seed]
    return "".join(get_char(seed, i) for i in range(start, start + length))


if __name__ == "__main__":
    print("\nRunning Calculations")
    test_p1 = part_1("test")
    print(f"Solution to part 1 testcase: {test_p1}")
    assert test_p1 == "dceacbed"
    solution_p1 = part_1("input")
    print(f"Solution to part 1: {solution_p1}")
    if solution_p1:
        pyperclip.copy(solution_p1)

    print("")
    test_p2 = part_2("test")
    print(f"Solution to part 2 testcase: {test_p2}")
    assert test_p2 == "edebcaac"
    solution_p2 = part_2("input")
    print(f"Solution to part 2: {solution_p2}")
    if solution_p2:
        pyperclip.copy(solution_p2)
