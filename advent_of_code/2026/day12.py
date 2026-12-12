from helper import problem_data, transform, UP, RIGHT, DOWN, LEFT, unrestricted_neighbors_2D, maxsize
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit
from copy import deepcopy


problem_data_ = """Room "T":

92tt9
2929t
TTt2T
ttt29
99t9t

##.##
##..#
..#..
#...#
##.##


Room "t":

t9tt9
9t2tt
t9t9t
tt22t
9tt29

##.##
##..#
..#..
#..##
##.##


Room "9":

92229
ttt9t
t2ttt
t9t29
9tt9t

##.##
###.#
..#..
#.###
##.##


Room "2":

92299
222t2
222t2
9t222
29229

##.##
#..##
..#..
##..#
##.##
"""


def solve_positions_with_connections(positions, connections):
    H = max([x[1] for x in positions])
    W = max([x[0] for x in positions])
    p_exits = [ex for ex in positions if ex[0] == W-1 or ex[1] in [0, H-1]]
    p_connections = {}
    starts = [ex for ex in positions if ex[0] == 0]
    for start in starts:
        cache = {}
        def dp(x, y, steps):
            if (x, y) in cache and cache[(x, y)] <= steps:
                return
            cache[(x, y)] = steps
            possible_neighbors = connections[(x, y)]
            t = [[n, 1] for n in unrestricted_neighbors_2D(x, y, False) if n in positions]
            possible_neighbors.extend(t)
            for neighbor, distance in possible_neighbors:
                dp(*neighbor, steps+distance)

        dp(*start, 0)
        for target in p_exits:
            if target in cache:
                key = tuple(sorted([target, start]))
                p_connections[key] = (
                    cache[target]
                    if key not in p_connections
                    else min([p_connections[key], cache[target]])
                )
    return p_connections


def solve_positions(positions, exits):
    connections = {}
    for start in exits:
        targets = deepcopy(exits)
        targets.remove(start)
        cache = {}
        def dp(x, y, steps):
            if (x, y) in cache and cache[(x, y)] <= steps:
                return
            cache[(x, y)] = steps
            for neighbor in unrestricted_neighbors_2D(x, y, False):
                if neighbor in positions:
                    dp(*neighbor, steps+1)
        dp(*start, 0)
        for target in targets:
            if target in cache:
                key = tuple(sorted([target, start]))
                connections[key] = cache[target] if key not in connections else min([connections[key], cache[target]])
    return exits, connections

def p_get_positions(room_key, lookup):
    pattern = lookup[room_key][0]
    positions = set()
    h, w = len(pattern), len(pattern[0])
    expanded_connections = defaultdict(list)
    for y in range(h):
        for x in range(w):
            expanded_y = y*h
            expanded_x = x*w
            other_room = lookup[pattern[y][x]]
            for conn in other_room[3]:
                (left, right) = conn
                other_pattern_neighbor = 0
                left = (expanded_x + left[0], expanded_y + left[1])
                right = (expanded_x + right[0], expanded_y + right[1])
                distance = other_room[3][conn]
                expanded_connections[left].append([right, distance])
                expanded_connections[right].append([left, distance])
            for ex in other_room[2]:
                positions.add((expanded_x + ex[0], expanded_y + ex[1]))
    return positions, expanded_connections

def solve_room(room):
    positions = set()
    exits = set()
    for y in range(len(room)):
        for x in range(len(room[0])):
            if room[y][x] == ".":
                positions.add((x, y))
                if x == 0 or y == 0 or y == len(room)-1 or x == len(room[0])-1:
                    exits.add((x, y))
    return solve_positions(positions, exits)

rooms = [[line for line in room.splitlines() if line] for room in problem_data.split("\n\n\n")]
defined_rooms = {}
for room in rooms: 
    key = room[0].split('"')[1].split('"')[0]
    defined_rooms[key] = [[], []]
    for line in room[1:]:
        if "#" in line or "." in line:
            defined_rooms[key][1].append(line)
        else:
            defined_rooms[key][0].append(line)

for room in defined_rooms:
    exits, connections = solve_room(defined_rooms[room][1])
    defined_rooms[room].append(exits)
    defined_rooms[room].append(connections)

for room in defined_rooms:
    p_positions, p_connections = p_get_positions(room, defined_rooms)
    # print(f'\n\n{room}')
    # for y in range(25):
    #     for x in range(25):
    #         print(" " if (x, y) not in p_positions else "#", end='')
    #     print()
    connections = solve_positions_with_connections(p_positions, p_connections)
    assert len(connections) <= 1, "trivial brute force if given this constraint"
    defined_rooms[room].append(connections)


candidates = ["T"]
for recursion_step in range(8):
    for cand in candidates:
        cand = defined_rooms[cand][4]
        pass


OPT = []

# Start with 1 expanded pattern
# We are assumed to be given only 1 entry point
# Get all exit points reachable with distance (connections dict)
# Finally we expand all the exit points into a singular pattern
# We can cache singular patterns to make access O(1)


# T
# we start somewhere
# query conn to other exits
# expand the node at each exit
# query conn from entry point to exits
# expand those nodes
# keep recursing until at right side
