from helper import problem_data, transform, UP, RIGHT, DOWN, LEFT, unrestricted_neighbors_2D
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit
from copy import deepcopy

problem_data = """..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""


bases = {'|': 2,
'-': 3,
'F': 5,
'7': 7,
'L': 11,
'J': 13}

part_1 = 0
positions = {}
damaged_positions = []
max_y = len(problem_data.splitlines())
max_x = len(problem_data.splitlines()[0])
for y, row in enumerate(problem_data.splitlines()):
    for x, cell in enumerate(row):
        if cell == ".":
            damaged_positions.append((x, y))
        positions[(x, y)] = cell

prev_len_damaged = -1
while len(damaged_positions) != prev_len_damaged:
    prev_len_damaged = len(damaged_positions)
    temp = set()
    for damaged_position in damaged_positions:
        (x, y) = damaged_position
        up, down, left, right = unrestricted_neighbors_2D(x, y, False)
        up_blocked = up not in positions or positions[up] in ["L", "J", "-"]
        down_blocked =  down not in positions or positions[down] in ["F", "7", "-"]
        right_blocked = right not in positions or positions[right] in ["F", "L", "|"]
        left_blocked = left not in positions or positions[left] in ["J", "7", "|"]
        if not left_blocked and not right_blocked:
            positions[damaged_position] = "-"
        elif not up_blocked and not down_blocked:
            positions[damaged_position] = "|"
        elif not down_blocked and not right_blocked:
            positions[damaged_position] = "F"
        elif not down_blocked and not left_blocked:
            positions[damaged_position] = "7"
        elif not up_blocked and not right_blocked:
            positions[damaged_position] = "L"
        elif not up_blocked and not left_blocked:
            positions[damaged_position] = "J"
        else:
            temp.add(damaged_position)
    damaged_positions = temp

for pos, char in positions.items():
    (x, y) = pos
    part_1 += (1 + y + x*1000)*bases[char] if char in bases else 0
print(part_1)


for y in range(max_y):
    for x in range(max_x):
        print(positions[(x, y)] if (x, y) in positions else ".", end="")
    print()
