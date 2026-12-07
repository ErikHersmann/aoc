from helper import problem_data, transform, UP, RIGHT, DOWN, LEFT, throw
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit
from copy import deepcopy

ats = defaultdict(tuple)
froms = defaultdict(tuple)
betweens = defaultdict(tuple)
extended_betweens = defaultdict(tuple)


for line in problem_data.splitlines():
    if "from" in line:
        left, right = line.split(" is ")
        rights = right.split(" from ")
        middle = tuple(map(int, rights[0].split(",")))
        froms[left] = (middle, rights[1])
        froms[rights[1]] = tuple([tuple([-middle[0], -middle[1]]), left])
    elif "between" in line:
        left, right = line.split(" is between ")
        rights = right.split(" and ")
        betweens[left] = tuple(rights)
        extended_betweens[rights[0]] = tuple([rights[1], left])
        extended_betweens[rights[1]] = tuple([rights[0], left])
    elif "at" in line:
        left, right = line.split(" is at ")
        rights = map(int, right.split(","))
        ats[left] = tuple(rights)
        continue
    else:
        throw()
        
current_x_keys = set()
x_key_path = []


while "SHOVEL" not in ats and "X" not in ats:
    for key in ats:
        if key in froms:
            froms.pop(key)
        if key in betweens:
            betweens.pop(key)
        if key in extended_betweens:
            extended_betweens.pop(key)
    from_keys = deepcopy(list(froms.keys()))
    for from_key in from_keys:
        (coords, target) = froms[from_key]
        if target in ats:
            (x, y) = ats[target]
            ats[from_key] = (x+coords[0], y+coords[1])
            froms.pop(from_key)
    between_keys = deepcopy(list(betweens.keys()))
    for between_key in between_keys:
        (first, second) = betweens[between_key]
        if first in ats and second in ats:
            first = ats[first]
            second = ats[second]
            ats[between_key] = ((first[0] + second[0])//2, (first[1]+second[1])//2)
            betweens.pop(between_key)

    extended_between_keys = deepcopy(list(extended_betweens.keys()))
    for extended_between_key in extended_between_keys:
        first, second = extended_betweens[extended_between_key]
        if first in ats and second in ats:
            first = ats[first]
            second = ats[second]
            ats[extended_between_key] = (
                first[0] + 2 * (second[0] - first[0]),
                first[1] + 2 * (second[1] - first[1]),
            )
            extended_betweens.pop(extended_between_key)
            
    # Combine information from multiple dicts such as if A is x, y from B and B between C and D then C is x*,y* from A, obviously this should go to any depth
    # maybe an approach that builds up the froms dictionary in each iteration
    # Print out the entire chain starting from X until the most recent key is no longer in a dictionary
    print(len(ats), len(froms), len(betweens), len(extended_betweens))
print(",".join([str(x) for x in ats["SHOVEL"]]))
print(",".join([str(x) for x in ats["X"]]))
