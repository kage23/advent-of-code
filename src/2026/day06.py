import math


def parse_connections(lines):
    grid = {}
    for line in lines:
        id, connections = line.split('-')
        connections = list(map(int, connections.split(',')))
        id = int(id)
        if id not in grid:
            grid[id] = set(connections)
        else:
            for c in connections:
                grid[id].add(c)
        for c in connections:
            if c not in grid:
                grid[c] = {id}
            else:
                grid[c].add(id)
    return grid


def unwrap(grid):
    if len(grid) == 1:
        return grid

    corners_and_edges = [id for id, connections in grid.items() if len(connections) < 4]

    for id in corners_and_edges:
        grid.pop(id)

    for id, connections in grid.items():
        grid[id] = set(filter(lambda c: c in grid, connections))

    return unwrap(grid)


def make_grid(connections_dict):
    grid_by_id = {}
    grid_by_coords = {}
    current_location = None

    # find a corner
    for cid, connections in connections_dict.items():
        if len(connections) == 2:
            grid_by_id[cid] = (0, 0)
            grid_by_coords[(0, 0)] = cid
            current_location = (0, 0)
            break

    last_row = False
    while len(grid_by_id) < len(connections_dict):
        row, col = current_location
        if row == 0:
            if col == 0:
                connections = connections_dict[grid_by_coords[(0, 0)]]
                cid = list(connections)[0]
                current_location = (0, 1)
                grid_by_id[cid] = current_location
                grid_by_coords[current_location] = cid
            else:
                # from the current location's connections, choose the one that is not already
                # in the grid, and that has either three or two connections itself (not four)
                connections = connections_dict[grid_by_coords[current_location]]
                # if we only have two connections, we're at the corner and should move on to row 1
                if len(connections) == 2:
                    og_corner = grid_by_coords[(0, 0)]
                    cid = list(filter(lambda c: c not in grid_by_id, connections_dict[og_corner]))[0]
                    current_location = (1, 0)
                    grid_by_id[cid] = current_location
                    grid_by_coords[current_location] = cid
                else:
                    for co in connections:
                        if co in grid_by_id:
                            continue
                        co_connections = connections_dict[co]
                        if len(co_connections) == 2 or len(co_connections) == 3:
                            cid = co
                            current_location = (0, current_location[1] + 1)
                            grid_by_id[cid] = current_location
                            grid_by_coords[current_location] = cid
                            break
        else:
            cid = grid_by_coords[current_location]
            connections = connections_dict[cid]
            if len(connections) == 2:
                last_row = True
            if len(connections) == 3 and col != 0 and not last_row:
                # time to wrap to the next line
                start_of_row = grid_by_coords[(current_location[0], 0)]
                connections = connections_dict[start_of_row]
                cid = list(filter(lambda c: c not in grid_by_id, connections))[0]
                current_location = (current_location[0] + 1, 0)
                grid_by_id[cid] = current_location
                grid_by_coords[current_location] = cid
                continue
            id_to_match = grid_by_coords[(current_location[0] - 1, current_location[1] + 1)]
            cid = list(filter(lambda c: c not in grid_by_id and id_to_match in connections_dict[c], connections))[0]
            current_location = (current_location[0], current_location[1] + 1)
            grid_by_id[cid] = current_location
            grid_by_coords[current_location] = cid

    return grid_by_id, grid_by_coords


def v_flip(grid_by_coords, size):
    grid_by_id = {}
    new_grid_by_coords = {}
    for coord, id in grid_by_coords.items():
        new_coord = (size - 1 - coord[0], coord[1])
        grid_by_id[id] = new_coord
        new_grid_by_coords[new_coord] = id
    return grid_by_id, new_grid_by_coords


def h_flip(grid_by_coords, size):
    grid_by_id = {}
    new_grid_by_coords = {}
    for coord, id in grid_by_coords.items():
        new_coord = (coord[0], size - 1 - coord[1])
        grid_by_id[id] = new_coord
        new_grid_by_coords[new_coord] = id
    return grid_by_id, new_grid_by_coords


def part_1(lines):
    connections_dict = parse_connections(lines)
    center = unwrap(connections_dict)
    print("part 1:", list(center.keys())[0])


def part_2(lines, for_real):
    connections_dict = parse_connections(lines)

    target_1 = (47, 30) if for_real else (11, 20)
    target_2 = (29, 59) if for_real else (10, 22)
    target_3 = (56, 35) if for_real else (12, 20)

    offset_1_to_2 = (target_2[0] - target_1[0], target_2[1] - target_1[1])
    # offset_2_to_3 = (target_3[0] - target_2[0], target_3[1] - target_2[1])
    # offset_1_to_3 = (target_3[0] - target_1[0], target_3[1] - target_1[1])

    # make the grid
    grid_by_id, grid_by_coords = make_grid(connections_dict)

    # flip it around to orient it correctly
    size = int(math.sqrt(len(grid_by_id)))
    if grid_by_id[1][0] + offset_1_to_2[0] != grid_by_id[2][0]:
        grid_by_id, grid_by_coords = v_flip(grid_by_coords, size)
    if grid_by_id[1][1] + offset_1_to_2[1] != grid_by_id[2][1]:
        grid_by_id, grid_by_coords = h_flip(grid_by_coords, size)

    # then shift the whole grid around left or right or up or down to get
    # 1, 2, 3 at the correct coords
    row_offset = target_1[0] - grid_by_id[1][0]
    col_offset = target_1[1] - grid_by_id[1][1]
    ...

    # then find the coords of the target light
    target_light = 2026 if for_real else 7
    target_coords = grid_by_id[target_light]
    target_coords = (target_coords[0] + row_offset, target_coords[1] + col_offset)

    print("part 2:", ",".join(list(map(str, target_coords))))


def main():
    with open("./inputs/day06.txt") as file:
        lines = list(map(str.strip, file.readlines()))
    part_1(lines)
    part_2(lines, True)


if __name__ == "__main__":
  main()
