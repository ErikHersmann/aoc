from helper import problem_data, unrestricted_neighbors_2D
from collections import defaultdict
from math import prod

counters = defaultdict(int)
for line in problem_data.splitlines():
    counters[int(line)] += 1

s = [x[0] for x in sorted(counters.items(), key=lambda x: x[1])]
print(prod(s[-3:]))
print(prod(s[:3]))
