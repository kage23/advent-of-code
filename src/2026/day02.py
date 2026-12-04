distance_map = {
    "r": {
        "r": 6,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    },
    "o": {
        "r": 5,
        "o": 6,
        "y": 1,
        "g": 2,
        "b": 3,
        "v": 4,
    },
    "y": {
        "r": 4,
        "o": 5,
        "y": 6,
        "g": 1,
        "b": 2,
        "v": 3,
    },
    "g": {
        "r": 3,
        "o": 4,
        "y": 5,
        "g": 6,
        "b": 1,
        "v": 2,
    },
    "b": {
        "r": 2,
        "o": 3,
        "y": 4,
        "g": 5,
        "b": 6,
        "v": 1,
    },
    "v": {
        "r": 1,
        "o": 2,
        "y": 3,
        "g": 4,
        "b": 5,
        "v": 6,
    },
}


def main():
    with open("./inputs/day02.txt") as file:
        lines = file.readlines()
    part_1(lines)
    part_2(lines)


def part_1(lines):
    print("part 1:", get_distance(lines[0]))


def get_distance(line):
    distance = 0
    current_position = "r"
    for char in line:
        distance += distance_map[current_position][char]
        current_position = char
    return distance

sort_order = ["r", "v", "b", "g", "y", "o"]


def part_2(lines):
    new_line = sorted(lines[0], key=lambda char: sort_order.index(char))
    print("part 2:", get_distance(new_line), "".join(new_line))


if __name__ == "__main__":
  main()
