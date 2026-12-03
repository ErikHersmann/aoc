from helper import problem_data
from math import sqrt, prod
from collections import defaultdict


problem_data = """#.###
.##.#
##.##
.#.#.
.##.#
"""


points = set()
rows = defaultdict(set)
cols = defaultdict(set)

for row_idx, row in enumerate(problem_data.splitlines()):
    for col_idx, col in enumerate(row):
        if col == "#":
            points.add((row_idx, col_idx))
            rows[row_idx].add(col_idx)
            cols[col_idx].add(row_idx)

# squares = set()
# for point in points:
#     (row, col) = point
#     # Check for horizontally aligned points
#     for tr_point_col in rows[row]:
#         if tr_point_col <= col:
#             continue
#         # Check whether there is a vertical point below that one that has horizontal neighbors that are flush with start
#         tr_point = (row, tr_point_col)
#         for br_point_row in cols[tr_point[1]]:
#             if br_point_row <= row:
#                 continue
#             br_point = (br_point_row, tr_point_col)
#             for bl_point_col in rows[br_point[0]]:
#                 if bl_point_col != col:
#                     continue
#                 bl_point = (br_point_row, bl_point_col)
#                 if tr_point_col - col != br_point_row - row:
#                     continue
#                 squares.add((point, tr_point, br_point, bl_point))
# pass
# print(len(squares))


squares = set()
for first_point in points:
    row, col = first_point
    # second point is defined as having a column greater
    # third point is defined as having a lower row than second point
    # fourth point is defined as having a lower column than third point
    # Calculate vector for each and compare equality of vectors (length and direction (including rotation))
    for second_point in points:
        if second_point == first_point or second_point[1] <= col or second_point[0] <= row:
            continue
        vector_1 = (second_point[0]-row, second_point[1]-col)
        for third_point in points:
            if first_point == third_point or second_point == third_point or third_point[0] <= second_point[0]:
                continue
            vector_2 = (third_point[0]-second_point[0], third_point[1]-second_point[1])
            for fourth_point in points:
                cur = sorted([first_point, second_point, third_point, fourth_point])
                if fourth_point[1] >= third_point[1] or len(set(cur)) != 4:
                    continue
                vector_3 = (fourth_point[0]-third_point[0], fourth_point[1]-third_point[1])
                vector_4 = (first_point[0]-fourth_point[0], first_point[1]-fourth_point[1])
                vec_lengths = [abs(x[0]) + abs(x[1]) for x in [vector_1, vector_2, vector_3, vector_4]]
                if not all([vec == vec_lengths[0] for vec in vec_lengths]):
                    continue
                squares.add(tuple(cur))
print(len(squares))
