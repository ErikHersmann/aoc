from helper import problem_data
from copy import deepcopy

# problem_data = """acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
# acc = acc + 1 if acc > 2380
# acc = 4765 - acc if acc < 2382
# acc = acc + -1 if acc < 2384
# acc = 4769 - acc if acc < 2385
# acc = acc + -359
# """
s = ["acc = 2026"]
for line in problem_data.splitlines():
    if "if" in line:
        line += " else acc"
    s.append(line)
loc = {}
source_code = "\n".join(s)
source_s = deepcopy(s)
exec(source_code, globals(), loc)
print(loc["acc"])

def get_accs(accs, nums, acc_is_left, left_negated, right_negated, operator_is_minus):
    if acc_is_left:
        if left_negated:
            if operator_is_minus:
                if right_negated:
                    accs = [[num - acc_i for acc_i in acc] for acc in accs]
                    # nums = [num - acc_i for acc_i in nums]
                else:
                    accs = [[-num - acc_i for acc_i in acc] for acc in accs]
                    # nums = [-num - acc_i for acc_i in nums]
            else:
                if right_negated:
                    accs = [[-num - acc_i for acc_i in acc] for acc in accs]
                    # nums = [-num - acc_i for acc_i in nums]
                else:
                    accs = [[num - acc_i for acc_i in acc] for acc in accs]
                    # nums = [num - acc_i for acc_i in nums]
        else:
            if operator_is_minus:
                if right_negated:
                    accs = [[acc_i - num for acc_i in acc] for acc in accs]
                    # nums = [acc_i - num for acc_i in nums]
                else:
                    accs = [[acc_i + num for acc_i in acc] for acc in accs]
                    # nums = [acc_i + num for acc_i in nums]
            else:
                if right_negated:
                    accs = [[acc_i + num for acc_i in acc] for acc in accs]
                    # nums = [acc_i + num for acc_i in nums]
                else:
                    accs = [[acc_i - num for acc_i in acc] for acc in accs]
                    # nums = [acc_i - num for acc_i in nums]
    else:
        if right_negated:
            if operator_is_minus:
                if left_negated:
                    accs = [[acc_i + num for acc_i in acc] for acc in accs]
                    # nums = [acc_i + num for acc_i in nums]
                else:
                    accs = [[acc_i - num for acc_i in acc] for acc in accs]
                    # nums = [acc_i - num for acc_i in nums]
            else:
                if left_negated:
                    accs = [[-num - acc_i for acc_i in acc] for acc in accs]
                    # nums = [-num - acc_i for acc_i in nums]
                else:
                    accs = [[num - acc_i for acc_i in acc] for acc in accs]
                    # nums = [num - acc_i for acc_i in nums]
        else:
            if operator_is_minus:
                if left_negated:
                    accs = [[-num - acc_i for acc_i in acc] for acc in accs]
                    # nums = [-num - acc_i for acc_i in nums]
                else:
                    accs = [[num - acc_i for acc_i in acc] for acc in accs]
                    # nums = [num - acc_i for acc_i in nums]
            else:
                if left_negated:
                    accs = [[acc_i + num for acc_i in acc] for acc in accs]
                    # nums = [acc_i + num for acc_i in nums]
                else:
                    accs = [[acc_i - num for acc_i in acc] for acc in accs]
                    # nums = [acc_i - num for acc_i in nums]
    accs = [x if x[1] > x[0] else [x[1], x[0]] for x in accs]
    return accs, nums


idxxx = 0
accs = [tuple([2026, 2026])]
nums = set([2026])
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
        accs, nums = get_accs(
            accs, nums, acc_is_left, left_negated, right_negated, operator_is_minus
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
        accs_i, nums_i = get_accs(
            accs, nums, acc_is_left, left_negated, right_negated, operator_is_minus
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
        # nums = [x for x in nums if (bigger and x <= right_side_num) or (not bigger and x >= right_side_num)]
        # nums_i  = [x for x in nums_i if (bigger and x > right_side_num) or (not bigger and x < right_side_num)]
        # nums.extend(nums_i)
        # nums = set(nums)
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
    print(
        idxxx,
        # accs,
        sum([y[1] - y[0] + 1 for y in accs]),
    )

