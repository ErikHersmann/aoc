from helper import problem_data, transform, UP, RIGHT, DOWN, LEFT
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit
from copy import deepcopy

def part_1(seed, start, length):
    ptr = 0
    while len(seed) < start+length:
        extension = seed[ptr:ptr+ptr+1]
        rev = extension[::-1]
        seed += rev
        ptr += 1
    return seed[start-1:start-1+length]


problem_data = """Seed: abcde
Password start: 60
Password length: 8"""
problem_data = problem_data.splitlines()
M = 100000000000000
seed = problem_data[0].split(": ")[1]
start = int(problem_data[1].split(": ")[1]) * M
length = int(problem_data[2].split(": ")[1])


print(part_1(seed, 109544511, 219089022 - 109544511))
# (109544511, 219089022)[third](5999999999886822, 6000000109431333)[fourth]
# We need to find all source ranges that cover the entire [third] area

# Start looking for source range mapping indices
# Once our source range would map into something map_start+length that is bigger than [third] start
# We keep on collecting source ranges
# Once our map_start+length > [third] start + length we are done
# We now should have computable source ranges, that can be stitched together into [third]
# Finally we reverse [third] and get out [fourth]

while start+length > 10000:
    current_length = len(seed)
    i = 0
    right = (0, 0)
    while right[1] < start + length:
        current_length += i+1
        left = (i, i+i)
        right = (current_length-i, current_length)
        i += 1
    print(left, right)
    start = left[0]
    length = left[1]-left[0]


# If it wasn't reversed:
# i-th letter corresponds to i - seed_length - offset - (offset_in_pattern from 0)
# offset = length%seed_length
