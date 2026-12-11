def parse_conditional(conditional, acc):
    bits = conditional.split(" ")
    check_value = int(bits[2])
    if bits[1] == '<':
        return acc < check_value
    elif bits[1] == '>':
        return acc > check_value


def execute_command(command, acc):
    bits = command.split(" ")
    if bits[1] == '+':
        return acc + int(bits[2])
    elif bits[1] == '-':
        return int(bits[0]) - acc
    return acc


def execute_command_backwards(command, acc):
    """
    2026    acc = acc + 48 if acc < 460         ->  2026
    2026    acc = 1538 - acc                    ->  -488
    -488    acc = 2109 - acc if acc > 1055      ->  -488
    -488    acc = acc + 513                     ->  25
    25      acc = acc + -8 if acc > 1554        -> 25
    25      acc = 3937 - acc                    -> 3912
    3912    acc = 4773 - acc if acc > 2385      ->  861
    861     acc = acc + 1 if acc > 2380         ->  861
    861     acc = 4765 - acc if acc < 2382      -> 3904
    3904    acc = acc + -1 if acc < 2384        -> 3904
    3904    acc = 4769 - acc if acc < 2385      -> 3904
    3904    acc = acc + -359                    -> 3545
    """

    bits = command[0].split(" ")
    provisional = 0

    if bits[1] == '+':
        provisional =  acc - int(bits[2])
    elif bits[1] == '-':
        provisional =  int(bits[0]) - acc

    if len(command) == 1:
        return [provisional]

    good_ones = []
    if parse_conditional(command[1], provisional):
        good_ones.append(provisional)

    if not parse_conditional(command[1], acc):
        good_ones.append(acc)

    return good_ones



def parse_line(line, acc):
    _, expression = line.split(" = ")
    command = expression.split(" if ")
    if len(command) == 1 or parse_conditional(command[1], acc):
        acc = execute_command(command[0], acc)
    return acc


def parse_line_backwards(line, ids):
    _, expression = line.split(" = ")
    command = expression.split(" if ")
    new_ids = set()
    for id in ids:
        next_ids = execute_command_backwards(command, id)
        for n in next_ids:
            new_ids.add(n)
    return list(new_ids)


def part_1(lines, acc, print_answer = True):
    for line in lines:
        acc = parse_line(line, acc)

    if print_answer:
        print("part 1:", acc)

    return acc


def part_2(lines):
    ids = [2026]

    for line in reversed(lines):
        ids = parse_line_backwards(line, ids)

    print("part 2:", len(ids))


def main():
    with open("./inputs/day11.txt") as file:
        lines = list(map(str.strip, file.readlines()))

    part_1(lines, 2026)
    part_2(lines)


if __name__ == "__main__":
  main()
