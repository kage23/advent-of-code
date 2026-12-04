from functools import reduce


def main():
    with open("./inputs/day01.txt") as file:
        lines = file.readlines()
    part_1(lines)
    part_2(lines)


def part_1(lines):
    counts = {}

    for line in lines:
        number = int(line)
        counts[number] = counts.get(number, 0) + 1

    counts_list = [{ "n": number, "c": count} for number, count in counts.items()]
    counts_list.sort(key=lambda x: x["c"] * -1)
    top_three = counts_list[:3]
    print("part 1:", top_three, reduce(lambda result, current: result * current, [x["n"] for x in top_three]))


def part_2(lines):
    counts = {}

    for line in lines:
        number = int(line)
        counts[number] = counts.get(number, 0) + 1

    counts_list = [{"n": number, "c": count} for number, count in counts.items()]
    counts_list.sort(key=lambda x: x["c"])
    top_three = counts_list[:3]
    print("part 2:", top_three, reduce(lambda result, current: result * current, [x["n"] for x in top_three]))


if __name__ == "__main__":
  main()
