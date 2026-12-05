from helper import problem_data
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit


setrecursionlimit(10**9)

problem_data = "[9] [*9] [/2] [1->9] [oct] [bksp]"

PART_1 = [True]
problem_data =  problem_data.split()
seen = set()

def dp(displayed_value, depth):
    if (
        (PART_1[0] and depth >= 4)
        or displayed_value in seen
        or len(str(displayed_value)) > 4
    ):
        return
    depth += 1
    seen.add(displayed_value)
    for inst in problem_data:
        if inst.startswith("[*"):
            inst = int(inst.removeprefix("[*").removesuffix("]"))
            dp(int(displayed_value) * inst, depth)
        elif inst.startswith("[/"):
            inst = int(inst.removeprefix("[/").removesuffix("]"))
            dp(int(displayed_value) // inst, depth)
        elif "->" in inst:
            inst = inst.removeprefix("[").removesuffix("]")
            left, right = inst.split("->")
            tar = int(str(displayed_value).replace(left, right))
            dp(tar, depth)
        elif "[oct]" == inst:
            tar = int(oct(int(displayed_value))[2:])
            dp(tar, depth)
        elif "[bksp]" == inst:
            displayed_value = str(displayed_value)
            if len(displayed_value) > 1:
                dp(int(displayed_value[:-1]), depth)
        else:
            inst = inst.removeprefix("[").removesuffix("]")
            if displayed_value == 0:
                dp(int(inst), depth)
            else:
                dp(int(str(displayed_value) + inst), depth)

dp(0, 0)
print(sum(seen))
