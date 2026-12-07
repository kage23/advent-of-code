import re


def press_gen(a: int):
    def press(display: int) -> int:
        if display == 0:
            return a
        return int(f"{display}{a}")
    return (press)


def mult_gen(a: int):
    def mult(display: int) -> int:
        return a * display
    return mult


def div_gen(a: int):
    def div(display: int) -> int:
        return display // a
    return div


def repl_gen(a: int, b: int):
    def repl(display: int) -> int:
        display = str(display)
        return int(display.replace(str(a), str(b)))
    return repl


def octal(display: int) -> int:
    return int(oct(display)[2:])


def bksp(display: int) -> int:
    if len(str(display)) == 1:
        return 0
    return int(str(display)[:-1])


def parse_buttons(line: str):
    buttons = {}
    for button in line.split(" "):
        if re.match(r"\[\d]", button):
            a = int(button[1:-1])
            buttons[button] = press_gen(a)
        if button.startswith("[*"):
            a = int(button[2:-1])
            buttons[button] = mult_gen(a)
        if button.startswith("[/"):
            a = int(button[2:-1])
            buttons[button] = div_gen(a)
        if re.match(r"\[\d->\d]", button):
            a, b = map(int, re.findall(r"\d+", button))
            buttons[button] = repl_gen(a, b)
        if button == "[oct]":
            buttons[button] = octal
        if button == "[bksp]":
            buttons[button] = bksp
    return buttons


def part_1(buttons):
    possible_numbers = set()
    possible_numbers.add(0)

    for button in buttons.values():
        display = 0

        # single press
        single_press_display = button(display)
        possible_numbers.add(single_press_display)

        # second press
        for button2 in buttons.values():
            second_press_display = button2(single_press_display)
            possible_numbers.add(second_press_display)

            # third press
            for button3 in buttons.values():
                third_press_display = button3(second_press_display)
                possible_numbers.add(third_press_display)


    print("part 1:", sum(possible_numbers))


def part_2(buttons):
    possible_numbers = [0]

    for display in possible_numbers:
        for button in buttons.values():
            new_display = button(display)
            if new_display not in possible_numbers and len(str(new_display)) <= 4:
                possible_numbers.append(new_display)
    print("part 2:", sum(possible_numbers))


def main():
    with open("./inputs/day05.txt") as file:
        lines = file.readlines()
    buttons = parse_buttons(lines[0])
    part_1(buttons)
    part_2(buttons)


if __name__ == "__main__":
  main()
