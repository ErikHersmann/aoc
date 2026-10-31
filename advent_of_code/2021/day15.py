from helper import problem_data, get_neighbors_2D, maxsize
from collections import defaultdict
from sys import setrecursionlimit

setrecursionlimit(10**7)


# classic dp

# problem_data = """1163751742
# 1381373672
# 2136511328
# 3694931569
# 7463417111
# 1319128137
# 1359912421
# 3125421639
# 1293138521
# 2311944581
# """

grid = [[int(c) for c in line] for line in problem_data.splitlines()]
n_rows = len(grid)
n_cols = len(grid[0])

bests = defaultdict(int)
def dp(x, y, risk):
    if risk >= bests[(n_cols-1, n_rows-1)] or ((x, y) in bests and bests[(x, y)] <= risk):
        return
    bests[(x, y)] = risk
    if y == n_rows-1 and x == n_cols-1:
        print(f"{bests[(n_cols-1, n_rows-1)]}")
        return
    # Sort neighbors greedily ?
    for neighbor in get_neighbors_2D(x, y, False, n_rows, n_cols):
        dp(*neighbor, risk + grid[neighbor[1]][neighbor[0]])

bests[(n_cols-1, n_rows-1)] = maxsize
dp(0, 0, 0)
print(f"Part 1: {bests[(n_cols-1, n_rows-1)]}")

# Part 2 result should not be obtained from dp but rather calculated as the map is generated from the input