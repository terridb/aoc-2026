from pathlib import Path


def part1(data):
    order = ['r', 'o', 'y', 'g', 'b', 'v']
    steps = 0
    previous_letter = 'r'

    for letter in data:
        index = order.index(letter)
        previous_index = order.index(previous_letter)

        distance = (index - previous_index) % len(order)
        if index <= previous_index:
            if distance == 0:
                steps += len(order)
            else:
                steps += distance
        else:
            steps = steps + (index - previous_index)

        previous_letter = letter

    return steps


def main():
    data = (Path(__file__).parent / "input.txt").read_text()
    print("Part 1:", part1(data))
    # print("Part 2:", part2(lines))


if __name__ == "__main__":
    main()
