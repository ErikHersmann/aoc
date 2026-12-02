from helper import problem_data
from collections import defaultdict

pattern = [x for x in "roygbv"]

counts = defaultdict(int)
for char in problem_data:
    counts[char] += 1
reordered = ""
for val in "r v b g y o".split():
    reordered += val * counts[val]
totals = [0, 0]
prevs = [0, 0]
for a, b in zip(problem_data, reordered):
    for idx, var in enumerate([a, b]):
        cur = pattern.index(var)
        # This should probably just be a oneliner mod for both branches
        if prevs[idx] < cur:
            totals[idx] += cur - prevs[idx]
        else:
            totals[idx] += 6 - abs(prevs[idx] - cur)
        prevs[idx] = cur

print(f"Part 1: {totals[0]}")
print(f"Part 2: {totals[1]}")
