from helper import problem_data, transform, UP, RIGHT, DOWN, LEFT
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit
from copy import deepcopy


# problem_data = """7-8
# 2026-9,8
# 1-4,2026
# 5-7,2026,2
# 9-2,4
# 3-1
# 8-3
# """
positions = {"1": (47, 30), "2": (29,59), "3": (56, 35)}
# positions = {"1": (11,20),"2": (10,22), "3":(12,20)}

graph = defaultdict(set)
visited = set()
EDGES = []

coords = defaultdict(tuple)

for line in problem_data.splitlines():
    node, right = line.split("-")
    rights = right.split(",")
    for o_node in rights:
        graph[node].add(o_node)
        graph[o_node].add(node)
print(len(graph))


LL_NEIGHBORS = None
secondary_neighbors = None
DIR = UP

POS = (0, 0)
transformation = {RIGHT: DOWN, DOWN: LEFT, LEFT: UP, UP: RIGHT}
layer = 0
while True:
    corners = set()
    edges = set()
    unvisited = set()
    for key, value in graph.items():
        unvisited_value = [x for x in value if x not in visited]
        for other in unvisited_value:
            unvisited.add(other)
        if len(unvisited_value) == 2:
            corners.add(key)
        if len(unvisited_value) == 3:
            edges.add(key)
    if len(unvisited) == 1:
        print(f"\nPart 1: {unvisited.pop()}")
        break
    if LL_NEIGHBORS:
        POS = (layer, layer)
        DIR = UP
        for corner in corners:
            lower_left = True
            for neighbor in LL_NEIGHBORS:
                if neighbor not in graph[corner]:
                    lower_left = False
                    break
            if lower_left:
                cur = corner
                corners.remove(cur)
                LL_NEIGHBORS = [x for x in graph[cur] if x not in visited]
                break
        else:
            assert False, layer

    else:
        cur = corners.pop()
        LL_NEIGHBORS = graph[cur]
    EDGES.append([cur])
    visited.add(cur)
    coords[cur] = POS
    POS = tuple(POS[x] + DIR[x] for x in range(2))
    neighbors = graph[cur]
    # if secondary_neighbors:
    #     cur = [x for x in neighbors if x in edges and secondary_neighbors in graph[x]][0]
    #     secondary_neighbors = cur
    # else:
    cur = [x for x  in neighbors if x in edges][0]
        # secondary_neighbors = cur
    EDGES[-1].append(cur)
    edges.remove(cur)
    coords[cur] = POS
    visited.add(cur)
    while len(corners) or len(edges):
        while cur not in corners:
            neighbors = graph[cur]
            cur = [x for x in neighbors if x not in visited and (x in edges or x in corners)]
            if len(cur) < 1:
                break
            cur = cur[0]
            visited.add(cur)
            if cur in corners:
                POS = tuple(POS[x] + DIR[x] for x in range(2))
                coords[cur] = POS
                DIR = transformation[DIR]
                corners.remove(cur)
                EDGES.append([cur])
            if cur in edges:
                edges.remove(cur)
                POS = tuple(POS[x] + DIR[x] for x in range(2))
                coords[cur] = POS
                EDGES[-1].append(cur)

    layer += 1

# for edge in EDGES:
#     for special_point in ["1", "2", "3", "2026"]:
#         if special_point in edge:
#             print(positions[special_point] if special_point in positions else "", len(edge), edge.index(special_point), len(edge)-edge.index(special_point), coords[special_point])
p4 = coords["2026"]
p1, p2, p3 = coords["1"], coords["2"], coords["3"]
v12, v13, v23 = (
    (p1[0] - p2[0], p1[1] - p2[1]),
    (p1[0] - p3[0], p1[1] - p3[1]),
    (p2[0] - p3[0], p2[1] - p3[1]),
)
ap1, ap2, ap3 = positions["1"], positions["2"], positions["3"]
av12, av13, av23 = (
    (ap1[0] - ap2[0], ap1[1] - ap2[1]),
    (ap1[0] - ap3[0], ap1[1] - ap3[1]),
    (ap2[0] - ap3[0], ap2[1] - ap3[1]),
)
print(p1, p2, p3, p4)
print(ap1, ap2, ap3)
print()
print(v12, v13, v23)
print(av12, av13, av23)
print()

v14 = (-p1[0] + p4[0], -p1[1] + p4[1])
v24 = (-p2[0] + p4[0], -p2[1] + p4[1])
v34 = (-p3[0] + p4[0], -p3[1] + p4[1])
# print(p4, v4)

# WAIT UNTIL THESE 3 are EQUAL OTHERWISE RETURN
print((ap1[0] + v14[0], ap1[1] + v14[1]))
print((ap2[0] + v24[0], ap2[1] + v24[1]))
print((ap3[0] + v34[0], ap3[1] + v34[1]))
print()

print((p1[0] + v14[0], p1[1] + v14[1]))
print((p2[0] + v24[0], p2[1] + v24[1]))
print((p3[0] + v34[0], p3[1] + v34[1]))


# Overlay a coordinate system with any anchor point previously, defined in coords
# The first outer corner chosen is (0, 0)
# After this is is done
# We grab our three points, calculate the 3 vectors between them in our "incorrect" coordinate system
# We grab our 3 positions from the problem statement also compute the correct vectors for those
# Next we try to solve the ES in a way to allows all 3 vectors to be correct somehow


# 36, 53 is the correct answer
