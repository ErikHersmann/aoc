from helper import problem_data, transform, UP, RIGHT, DOWN, LEFT
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit
from copy import deepcopy


problem_data = """Seed: abcde
Password start: 60
Password length: 8"""

problem_data = problem_data.splitlines()

M = 100000000000000
seed = problem_data[0].split(": ")[1]
start = int(problem_data[1].split(": ")[1]) * M
length = int(problem_data[2].split(": ")[1])


prev = ""
prev_prev = ""
# while len(seed) < 10000:
#     extension = seed[ptr:ptr+ptr+1]
#     rev = extension[::-1]
#     seed += rev
#     ptr += 1

# print(seed)

# print(seed[start-1:start-1+length])


# n + 1
# n + 2
# n + 3
# 


# If it wasn't reversed:
# i-th letter corresponds to i - seed_length - offset - (offset_in_pattern from 0)
# offset = length%seed_length