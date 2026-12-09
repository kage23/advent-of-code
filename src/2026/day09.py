def count_damaged_traces(board):
    count = sum(map(lambda r: len("".join(filter(lambda c: c == '.', r))), board))
    return count


def solve_char(board, ri, ci):
    connections = {
        "up": None,
        "down": None,
        "left": None,
        "right": None,
    }

    if ri == 0:
        connections["up"] = False
    else:
        up = board[ri-1][ci]
        if up in ['|', 'F', '7']:
            connections["up"] = True
        elif up in ['-', 'L', 'J', '#']:
            connections["up"] = False

    if ri == len(board)-1:
        connections["down"] = False
    else:
        down = board[ri+1][ci]
        if down in ['|', 'L', 'J']:
            connections["down"] = True
        elif down in ['-', 'F', '7', '#']:
            connections["down"] = False

    if ci == 0:
        connections["left"] = False
    else:
        left = board[ri][ci-1]
        if left in ['-', 'F', 'L']:
            connections["left"] = True
        elif left in ['|', 'J', '7', '#']:
            connections["left"] = False

    if ci == len(board[0])-1:
        connections["right"] = False
    else:
        right = board[ri][ci+1]
        if right in ['-', '7', 'J']:
            connections["right"] = True
        if right in ['|', 'L', 'F', '#']:
            connections["right"] = False

    if len([c[0] for c in connections.items() if c[1] == False]) == 2:
        if connections["up"] == False and connections["down"] == False:
            connections["left"] = True
            connections["right"] = True
        if connections["up"] == False and connections["right"] == False:
            connections["down"] = True
            connections["left"] = True
        if connections["up"] == False and connections["left"] == False:
            connections["down"] = True
            connections["right"] = True
        if connections["down"] == False and connections["right"] == False:
            connections["up"] = True
            connections["left"] = True
        if connections["down"] == False and connections["left"] == False:
            connections["up"] = True
            connections["right"] = True
        if connections["right"] == False and connections["left"] == False:
            connections["down"] = True
            connections["up"] = True

    if len([c[0] for c in connections.items() if c[1]]) == 2:
        if connections["up"] and connections["down"]:
            return '|'
        elif connections["left"] and connections["right"]:
            return '-'
        elif connections["down"] and connections["right"]:
            return 'F'
        elif connections["down"] and connections["left"]:
            return '7'
        elif connections["up"] and connections["right"]:
            return 'L'
        elif connections["up"] and connections["left"]:
            return 'J'

    return '.'


def solve_board(board):
    before_count = count_damaged_traces(board)
    new_board = []
    for ri, row in enumerate(board):
        new_row = ''
        for ci, char in enumerate(row):
            if char == '.':
                new_char = solve_char(board, ri, ci)
                new_row += new_char
            else:
                new_row += char
        new_board.append(new_row)
    after_count = count_damaged_traces(new_board)

    if before_count == after_count:
        return board
    else:
        return solve_board(new_board)


def get_print_time(board):
    time = 0
    costs = {
        '|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13,
    }
    for ri, row in enumerate(board):
        for ci, char in enumerate(row):
            position_factor = 1 + ri + (ci * 1000)
            if char in costs:
                time += costs[char] * position_factor
    return time


def part_1(lines):
    board = solve_board(lines)
    print_time = get_print_time(board)
    print("part 1:", print_time)


def part_2(lines):
    """
    i guess we'll need to do like a search tree or whatever where we try one tile
    at a time in each position or whatever

    start in 0,0
    it's an F, move right to 0,1
    it's a -, move right to 0,2
    it's a 7, move down to 1,2
    it's a .
        with a 7 above and nothing below, left, or right,
        it could be a |, a J, or an L
        so then we try | first
        if that leads to a contradiction, come back and try J
        then L
        etc.
    if we make it back to 0,0 AND there are no .'s left, good job, we did it

    list of search nodes, do a for loop through the list, append new search nodes to it as i go
    search node has board so far, current position, and previous position
    (so we know what direction we're going)
    first search node has 0,1 as current position and 0,0 as previous position
    if there are no options, just update the board in place on this search node
    append new search nodes to the list when there are options
    """
    ...


def main():
    with open("./inputs/day09-sample.txt") as file:
        lines = list(map(str.strip, file.readlines()))
    part_1(lines)
    part_2(lines)


if __name__ == "__main__":
  main()
