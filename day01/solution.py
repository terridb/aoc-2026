from pathlib import Path


def get_value(item):
    return item[1]


def count_lines(lines):
    counters = {}

    for line in lines:
        if line not in counters:
            counters.update({line: 1})
        else:
            counters[line] += 1

    return counters


def multiply_top3(sorted_counts):
    top3 = sorted_counts[0:3]
    return int(top3[0][0]) * int(top3[1][0]) * int(top3[2][0])


def part1(lines):
    counters = count_lines(lines)
    sorted_list = sorted(counters.items(), key=get_value, reverse=True)
    return multiply_top3(sorted_list)


def part2(lines):
    counters = count_lines(lines)
    sorted_list = sorted(counters.items(), key=get_value)
    return multiply_top3(sorted_list)


def main():
    data = (Path(__file__).parent / "input.txt").read_text()
    lines = data.splitlines()
    print("Part 1:", part1(lines))
    print("Part 2:", part2(lines))


if __name__ == "__main__":
    main()