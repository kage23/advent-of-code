def main():
    with open("./inputs/day04.txt") as file:
        lines = file.readlines()
    part_1(lines)
    # part_2(lines)


def part_1(lines):
    total = 0
    for line in lines:
        total += parse_line(line)
    print("part 1:", total)


def part_2(lines):
    line = "".join(map(lambda l: l.strip(), lines))
    print("part 2:", parse_line(line))


def parse_line(_line):
    letters_used = set()
    line = _line.strip()

    for letter in line:
        if letter != "?" and letter != '\n':
            letters_used.add(letter)

    if len(letters_used) == 0:
        return 1

    for i in range(len(letters_used), len(line) + 1):
        combos = build_combos("".join(letters_used), i)
        for combo in combos:
            if check_match(line, combo):
                return len(combo)

    return 0


def check_match(str1: str, str2: str) -> bool:
    if len(str1) >= len(str2):
        word1 = str1
        word2 = str2
    else:
        word1 = str2
        word2 = str1

    for i, char1 in enumerate(word1):
        char2 = word2[i % len(word2)]
        if char1 != char2 and char1 != '?' and char2 != '?':
            return False
    return True


combo_cache = {}

def build_combos(letters: str, size: int) -> list:
    key = f"{"".join(sorted(letters))}, {size}"
    if key in combo_cache:
        return combo_cache[key]

    combos = []

    for letter in letters:
        combo = letter
        if len(combo) == size:
            combos.append(combo)
        else:
            shorter_ones = build_combos(letters, size - 1)
            for shorter_one in shorter_ones:
                combos.append(f"{letter}{shorter_one}")

    combo_cache[key] = combos
    return combos




if __name__ == "__main__":
  main()
