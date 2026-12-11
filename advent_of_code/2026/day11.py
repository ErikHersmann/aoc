from helper import problem_data
from copy import deepcopy

s = ["acc = 2026"]
for line in problem_data.splitlines():
    if "if" in line:
        line += " else acc"
    s.append(line)
loc = {}
source_code = "\n".join(s)
source_s = deepcopy(s)
exec(source_code, globals(), loc)
print(f"Part 1: {loc["acc"]}")

def get_accs(accs, acc_is_left, left_negated, right_negated, operator_is_minus, num):
    if acc_is_left and left_negated and ((operator_is_minus and right_negated) or (not operator_is_minus and not right_negated)) or (
        not acc_is_left and not left_negated and ((not operator_is_minus and right_negated) or (operator_is_minus and not right_negated))
    ):
        accs = [[num - acc_i for acc_i in acc] for acc in accs]
    elif acc_is_left and left_negated and ((operator_is_minus and not right_negated) or (not operator_is_minus and right_negated)) or (
        not acc_is_left and left_negated and ((not operator_is_minus and right_negated) or (operator_is_minus and not right_negated))
    ):
        accs = [[-num - acc_i for acc_i in acc] for acc in accs]
    elif acc_is_left and not left_negated and ((operator_is_minus and right_negated) or (not operator_is_minus and not right_negated)) or (
        not acc_is_left and not left_negated and ((operator_is_minus and right_negated) or (not operator_is_minus and not right_negated))
    ):
        accs = [[acc_i - num for acc_i in acc] for acc in accs]
    elif (acc_is_left and not left_negated and ((operator_is_minus and not right_negated) or (not operator_is_minus and right_negated))) or (
        not acc_is_left and left_negated and ((operator_is_minus and right_negated) or (not operator_is_minus and not right_negated))
    ):
        accs = [[acc_i + num for acc_i in acc] for acc in accs]
    return [x if x[1] > x[0] else [x[1], x[0]] for x in accs]


idxxx = 0
accs = [tuple([2026, 2026])]
total = 1
s.pop(0)
src = s[::-1]
for line in src:
    raw_line = line
    idxxx += 1
    if "if" not in line:
        line = line.split("= ")[1].strip().split()
        acc_is_left = "acc" in line[0]
        left_negated = line[0].startswith("-")
        right_negated = line[2].startswith("-")
        operator_is_minus = line[1] == "-"
        if acc_is_left:
            num = int(line[2].removeprefix("-"))
        else:
            num = int(line[0].removeprefix("-"))
        accs = get_accs(
            accs, acc_is_left, left_negated, right_negated, operator_is_minus, num
        )
    else:
        right_side = line.split(" if ")[1].split()
        bigger = right_side[1] == ">"
        right_side_num = int(right_side[2])
        line = line.split("= ")[1].strip().split(" if ")[0].strip().split()
        acc_is_left = "acc" in line[0]
        left_negated = line[0].startswith("-")
        right_negated = line[2].startswith("-")
        operator_is_minus = line[1] == "-"
        if acc_is_left:
            num = int(line[2].removeprefix("-"))
        else:
            num = int(line[0].removeprefix("-"))
        accs_i = get_accs(
            accs, acc_is_left, left_negated, right_negated, operator_is_minus, num
        )
        # Cut the else branch here
        accs = [[acc_range[0], min(acc_range[1], right_side_num)] if bigger else [max(right_side_num, acc_range[0]), acc_range[1]] for acc_range in accs]
        accs = [x for x in accs if x[1] >= x[0]]
        # Cut the if branch here
        accs_i = [
            (
                [max(right_side_num+1, acc_i_range[0]), acc_i_range[1]]
                if bigger
                else [acc_i_range[0], min(acc_i_range[1], right_side_num-1)]
            )
            for acc_i_range in accs_i
        ]
        accs_i = [x for x in accs_i if x[1] >= x[0]]
        accs.extend(accs_i)
        accs = [[min(acc), max(acc)] for acc in accs]
        new_accs = []
        accs = sorted(accs, key=lambda x: x[0])
        pops = []
        for i in range(len(accs) - 1):
            left = accs[i]
            right = accs[i + 1]
            if left[1] >= right[0] - 1:
                pops.append(i)
                accs[i + 1] = tuple(
                    [min([left[0], right[0]]), max([left[1], right[1]])]
                )
        for pop_i in pops[::-1]:
            accs.pop(pop_i)
    accs = [[min(acc), max(acc)] for acc in accs]
print(f"Part 2: {sum([y[1] - y[0] + 1 for y in accs])}")
