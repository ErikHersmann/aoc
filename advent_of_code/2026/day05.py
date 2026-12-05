from helper import problem_data
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit

setrecursionlimit(10**9)
problem_data = [
    inst.removeprefix("[").removesuffix("]") for inst in problem_data.split()
]


def dp(current_number, number_of_button_presses):
    if (PART_1[0] and number_of_button_presses >= 4) or (
        not PART_1[0] and (len(str(current_number)) > 4 or current_number in seen)
    ):
        return
    number_of_button_presses += 1
    seen.add(current_number)
    for inst in problem_data:
        if inst.startswith("*"):
            dp(
                int(current_number) * int(inst.removeprefix("*")),
                number_of_button_presses,
            )
        elif inst.startswith("/"):
            dp(
                int(current_number) // int(inst.removeprefix("/")),
                number_of_button_presses,
            )
        elif "->" in inst:
            dp(
                int(str(current_number).replace(*inst.split("->"))),
                number_of_button_presses,
            )
        elif "oct" == inst:
            dp(int(oct(int(current_number))[2:]), number_of_button_presses)
        elif "bksp" == inst:
            current_number = str(current_number)
            if len(current_number) > 1:
                dp(int(current_number[:-1]), number_of_button_presses)
            else:
                dp(0, number_of_button_presses)
        else:
            if current_number == 0:
                dp(int(inst), number_of_button_presses)
            else:
                dp(int(str(current_number) + inst), number_of_button_presses)


seen = set()
PART_1 = [True]
dp(0, 0)
print(f"Part 1: {sum(seen)}")
seen = set()
PART_1 = [False]
dp(0, 0)
print(f"Part 2: {sum(seen)}")
