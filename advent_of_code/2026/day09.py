from helper import problem_data, transform, UP, RIGHT, DOWN, LEFT, unrestricted_neighbors_2D
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit
from copy import deepcopy

# problem_data = """..........
# .|.F..|...
# ..|....-..
# ...L.F-..J
# L...#...-.
# .....-...|
# ..7#L..|..
# |.........
# ..||..-.-.
# ..........
# """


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
        if y == 7:
            pass
        up, down, left, right = unrestricted_neighbors_2D(x, y, False)
        has_down_conn = down in positions and positions[down] in ["L", "J", "|"]
        has_up_conn = up in positions and positions[up] in ["F", "7", "|"]
        has_right_conn = right in positions and positions[right] in ["7", "J", "-"]
        has_left_conn = left in positions and positions[left] in ["L", "F", "-"]
        up_blocked = up not in positions or positions[up] in ["L", "J", "-", "#"]
        down_blocked =  down not in positions or positions[down] in ["F", "7", "-", "#"]
        right_blocked = right not in positions or positions[right] in ["F", "L", "|", "#"]
        left_blocked = left not in positions or positions[left] in ["J", "7", "|", "#"]
        if (has_left_conn and has_right_conn) or (up_blocked and down_blocked):
            positions[damaged_position] = "-"
        elif (has_up_conn and has_down_conn) or (left_blocked and right_blocked):
            positions[damaged_position] = "|"
        elif (has_down_conn and has_right_conn) or (left_blocked and up_blocked):
            positions[damaged_position] = "F"
        elif (has_left_conn and has_down_conn) or (up_blocked and right_blocked):
            positions[damaged_position] = "7"
        elif (has_up_conn and has_right_conn) or (left_blocked and down_blocked):
            positions[damaged_position] = "L"
        elif (has_up_conn and has_left_conn) or (right_blocked and down_blocked):
            positions[damaged_position] = "J"
        else:
            temp.add(damaged_position)
        pass
    damaged_positions = temp

for pos, char in positions.items():
    (x, y) = pos
    part_1 += (1 + y + x*1000)*bases[char] if char in bases else 0
print(part_1)


# for y in range(max_y):
#     for x in range(max_x):
#         print(positions[(x, y)] if (x, y) in positions else ".", end="")
#     print()


# |||....JLJ
# ||||..---7
# LJLJL----J


# |||F...JLJ
# ||||..---7
# LJLJL----J
