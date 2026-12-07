import re


def find_item(lines, item):
    locations = {}

    while len(lines) > 0 and item not in locations:
        lines, locations = parse_locations(lines, locations)

    return locations[item]


def parse_locations(lines, locations):
    remaining_lines = []
    for line in lines:
        words = line.split(' ')
        if words[1] == 'is' and words[2] == 'at':
            location = tuple(map(int, words[3].split(',')))
            locations[words[0]] = location
        elif words[1] == 'is' and words[3] == 'from' and words[4] in locations:
            offset = tuple(map(int, words[2].split(',')))
            location = (locations[words[4]][0] + offset[0], locations[words[4]][1] + offset[1])
            locations[words[0]] = location
        elif words[1] == 'is' and words[3] == 'from' and words[0] in locations:
            location_a = locations[words[0]]
            offset = tuple(map(lambda x: int(x) * -1, words[2].split(',')))
            new_location = (location_a[0] + offset[0], location_a[1] + offset[1])
            locations[words[4]] = new_location
        elif words[2] == 'between' and words[3] in locations and words[5] in locations:
            location = (
                (locations[words[3]][0] + locations[words[5]][0]) // 2,
                (locations[words[3]][1] + locations[words[5]][1]) // 2,
            )
            locations[words[0]] = location
        elif words[2] == 'between' and words[0] in locations and words[3] in locations:
            location_a = locations[words[3]]
            location_b = locations[words[0]]
            offset = (location_b[0] - location_a[0], location_b[1] - location_a[1])
            new_location = (location_b[0] + offset[0], location_b[1] + offset[1])
            locations[words[5]] = new_location
        elif words[2] == 'between' and words[0] in locations and words[5] in locations:
            remaining_lines.append(line)
            location_b = locations[words[0]]
            location_c = locations[words[5]]
            offset = (location_c[0] - location_b[0], location_c[1] - location_b[1])
            new_location = (location_b[0] - offset[0], location_b[1] - offset[1])
            locations[words[3]] = new_location
        else:
            remaining_lines.append(line)
    return remaining_lines, locations


def get_items_to_find(lines, item):
    items_to_find = [item]
    for i in items_to_find:
        lines_with_item = [line for line in lines if i in line.split(' ')]
        for w in " ".join(lines_with_item).split(" "):
            if (
                w not in items_to_find and
                w not in ["is", "at", "from", "between", "and"] and
                not re.search(r"\d", w)
            ):
                items_to_find.append(w)
    return items_to_find



def part_1(lines):
    shovel = find_item(lines, 'SHOVEL')
    print('part 1:', ",".join(map(str, shovel)))


def part_2(lines):
    items_to_find = get_items_to_find(lines, 'X')
    filtered_lines = [
        line for line in lines
        if len([word for word in line.split(' ') if word in items_to_find]) > 0
    ]
    x = find_item(filtered_lines, 'X')
    print('part 2:', ",".join(map(str, x)))


def main():
    with open("./inputs/day07.txt") as file:
        lines = list(map(str.strip, file.readlines()))
    part_1(lines)
    part_2(lines)


if __name__ == "__main__":
  main()
