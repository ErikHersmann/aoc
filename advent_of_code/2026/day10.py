from helper import problem_data, unrestricted_neighbors_2D, throw, UP, DOWN, RIGHT, LEFT, maxsize
from math import prod
from collections import defaultdict, deque
from itertools import product
from sys import setrecursionlimit
from copy import deepcopy

setrecursionlimit(0x7FFFFFFF)

def find_shelter(current, positions, targets):
    cache = {}
    def dp(x, y, steps):
        if (x, y) in cache and cache[(x, y)] <= steps:
            return
        cache[(x, y)] = steps
        if (x, y) in targets:
            return
        for neighbor in unrestricted_neighbors_2D(x, y, False):
            if neighbor not in positions:
                continue
            dp(*neighbor, steps+1)
    dp(*current, 0)
    best = []
    for target in targets:
        if target in cache:
            best.append(cache[target])
    assert len(best) == 1
    return best[0]


def find_shelter_2(current_positions, positions, targets):
    cache = {}
    best = 10000
    args_1 = deque()
    args_2 = deque()
    args_1.append(tuple(current_positions))
    args_2.append(0)
    while args_1:
        xys = args_1.popleft()
        steps = args_2.popleft()
        if steps >= best or (xys in cache and cache[xys] <= steps):
            continue
        cache[xys] = steps
        if all([pos in targets for pos in xys]):
            best = min(best, steps)
            continue
        for direction in [UP, DOWN, RIGHT, LEFT]:
            new_xys = []
            for xy in xys:
                t_xy = (xy[0]+direction[0], xy[1]+direction[1])
                new_xys.append(t_xy if t_xy in positions else xy)
            args_1.append(tuple(new_xys))
            args_2.append(steps+1)
    return best


def get_all(region):
    positions = set()
    robots = set()
    shelters = set()
    for y, row in enumerate(region.splitlines()):
        for x, cell in enumerate(row):
            if cell == "@":
                robots.add((x, y))
            elif cell == "S":
                shelters.add((x, y))
            if cell != "#":
                positions.add((x, y))
    return positions, robots, shelters

def part_1(region):
    instructions = 0
    positions, robots, shelters = get_all(region)
    for robot in robots:
        instructions += find_shelter(robot, positions, shelters)
    return instructions


def part_2(region):
    positions, robots, shelters = get_all(region)
    instructions = find_shelter_2(robots, positions, shelters)
    print(instructions)
    return instructions

# problem_data = """###################
# #@#...#@....#@....#
# #.#.#.#.###.#.#####
# #...#.#.#.#.#.#...#
# #.#####.#.#.#.#.#.#
# #....S#...#S#...#S#
# ###################

# #########################
# #@..#.#@....#@..#.#@....#
# #.###.#.#####.#.#.#####.#
# #.....#.#...#.#.#.#.#...#
# #####.#.#.###.###.#.#.###
# #....S#....S#....S#....S#
# #########################

# #########################
# #@..#...#@....#.#@......#
# #.#.#.#.#.#####.#.#.#####
# #.#...#.#.#.....#.#.....#
# #.#######.#.###.#.#####.#
# #...#...#.#...#.#.#...#.#
# #.#.#.###.###.#.#.###.#.#
# #.#....S#.....#S#...#..S#
# #########################"""


regions = problem_data.split("\n\n")


total_1 = []
total_2 = []
for region in regions:
    total_1.append(part_1(region))
    total_2.append(part_2(region))
print(f"Part 1: {prod(total_1)}")
print(f"Part 2: {prod(total_2)}")
