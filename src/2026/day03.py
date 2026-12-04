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
    with open("./inputs/day03.txt") as file:
        lines = file.readlines()
    part_1(lines)
    part_2(lines)


def part_1(lines):
    width = len(lines[0])
    trees = read_map(lines)
    squares = 0
    for tree in trees:
        (r, c) = tree
        for xc in range(c + 1, width):
            if (r, xc) in trees:
                size = xc - c
                xr = r + size
                if (xr, c) in trees and (xr, xc) in trees:
                    squares += 1
    print("part 1:", squares)


def part_2(lines):
    trees = read_map(lines)
    squares = set()
    for i1, tree_1 in enumerate(trees):
        (r1, c1) = tree_1
        for i2, tree_2 in enumerate(trees):
            if i2 > i1:
                (r2, c2) = tree_2
                offset_1 = r2 - r1
                offset_2 = c2 - c1
                tree_3 = (r2 - offset_2, c2 + offset_1)
                (r3, c3) = tree_3
                tree_4 = (r3 - offset_1, c3 - offset_2)
                if tree_3 in trees and tree_4 in trees:
                    tree_string = "-".join(map(str, sorted([tree_1, tree_2, tree_3, tree_4])))
                    squares.add(tree_string)
    print("part 2:", len(squares))



def read_map(lines):
    trees = set()
    for row, line in enumerate(lines):
        for col, char in enumerate(line):
            if char == "#":
                trees.add((row, col))
    return trees


if __name__ == "__main__":
  main()
