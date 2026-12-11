from functools import reduce
from math import inf
import re

from py_utils.AStar import AStar
from py_utils.utils import get_neighbors, manhattan_distance


def find_symbol(s, region):
    locations = []
    for ri, row in enumerate(region):
        for ci, char in enumerate(row):
            if char == s:
                locations.append((ri, ci))
    return locations


def find_closest_shelter(robot, shelters):
    shelter = None
    distance = inf
    for s in shelters:
        d = manhattan_distance(robot, s)
        if d < distance:
            distance = d
            shelter = s
    return shelter, distance


def get_available_neighbors(robot, region):
    neighbors = get_neighbors(robot, region)
    return list(filter(lambda n: region[n[0]][n[1]] in ['.', 'S'], neighbors))


def get_robot_score(robot, region):
    shelters = find_symbol('S', region)
    shelter, _ = find_closest_shelter(robot, shelters)
    distance, _ = AStar(
        lambda _, __: 1,
        lambda x: manhattan_distance(x, shelter),
        lambda x: get_available_neighbors(x, region),
        lambda x: x in shelters,
    ).find_path(robot)
    return distance


def get_robots_from_rs(rs):
    robot_strings = re.findall(r"(\(\d+, \d+\))", rs)
    return [tuple(map(int, robot_string[1:-1].split(', '))) for robot_string in robot_strings]


def region_score(region):
    robots = find_symbol('@', region)
    scores = [get_robot_score(robot, region) for robot in robots]
    return sum(scores)


def region_score_part_2(region):
    robots = find_symbol('@', region)
    shelters = find_symbol('S', region)

    def heuristic(rs):
        h_robots = get_robots_from_rs(rs)
        distances_to_shelters = []
        for robot in h_robots:
            shelter, _ = find_closest_shelter(robot, shelters)
            distances_to_shelters.append(manhattan_distance(robot, shelter))
        return sorted(distances_to_shelters)[0]

    def get_neighbor_nodes(rs):
        gnn_robots = get_robots_from_rs(rs)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        neighbor_nodes = []
        for direction in directions:
            next_robots = []
            for robot in gnn_robots:
                next = (robot[0] + direction[0], robot[1] + direction[1])
                next_robots.append(next if region[next[0]][next[1]] in ['.', 'S', '@'] else robot)
            neighbor_nodes.append(next_robots)
        return list(map(str, neighbor_nodes))

    def is_end(rs):
        is_end_robots = get_robots_from_rs(rs)
        return all(robot in shelters for robot in is_end_robots)

    distance, _ = AStar(
        lambda _, __: 1,  # distance
        heuristic,
        get_neighbor_nodes,
        is_end,
    ).find_path(str(robots))

    return distance


def part_1(regions):
    region_scores = [region_score(region) for region in regions]
    print("part 1:", reduce(lambda x, y: x * y, region_scores))


def part_2(regions):
    region_scores = [region_score_part_2(region) for region in regions]
    print(region_scores)
    print("part 2:", reduce(lambda x, y: x * y, region_scores))


def main():
    with open("./inputs/day10.txt") as file:
        lines = list(map(str.strip, file.readlines()))

    regions = []
    region = []
    for l in lines:
        if l == "":
            regions.append([*region])
            region = []
            continue
        else:
            region.append(l)
    regions.append([*region])

    part_1(regions)
    part_2(regions)


if __name__ == "__main__":
  main()
