from helper import problem_data
from collections import defaultdict

def main(part_1: bool):
    points = set()
    rows = defaultdict(set)
    cols = defaultdict(set)

    for row_idx, row in enumerate(problem_data.splitlines()):
        for col_idx, element in enumerate(row):
            if element == "#":
                points.add((row_idx, col_idx))
                rows[row_idx].add(col_idx)
                cols[col_idx].add(row_idx)
    total = 0
    for p1 in points:
        for p2 in (points if not part_1 else [(p1[0], x) for x in rows[p1[0]]]):
            if (p2[1] <= p1[1] or p2[0] > p1[0]):
                continue
            v1 = (p2[0]-p1[0], p2[1]-p1[1])
            v2 = (v1[1], -v1[0])
            p3 = (p2[0]+v2[0], p2[1]+v2[1])
            v3 = (-v1[0], -v1[1])
            p4 = (p3[0]+v3[0], p3[1]+v3[1])
            if p3 not in points or p4 not in points:
                continue
            total += 1
    return total


print(f"Part 1: {main(True)}")
print(f"Part 2: {main(False)}")
 
