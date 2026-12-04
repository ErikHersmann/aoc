from math import sqrt, prod
from collections import defaultdict
from helper import problem_data
from itertools import product

colors = "roygbv"

# problem_data = """rgbrgbrgbr
# ?rv
# o??v???y
# ??bg?v??
# ??b?????
# ???"""


combs = [
    [[*x] for x in product(colors, repeat=1)],
    [[*x] for x in product(colors, repeat=2)],
    [[*x] for x in product(colors, repeat=3)],
    [[*x] for x in product(colors, repeat=4)],
    [[*x] for x in product(colors, repeat=5)],
    [[*x] for x in product(colors, repeat=6)],
    [[*x] for x in product(colors, repeat=7)],
    [[*x] for x in product(colors, repeat=8)],
]


def calculate(line):
    for l in range(8):
        combinations = combs[l]
        for combination in combinations:
            ptr = 0
            cptr = 0
            while ptr < len(line):
                if line[ptr] != "?" and line[ptr] != combination[cptr]:
                    break
                ptr += 1
                cptr += 1
                cptr %= len(combination)
            else:
                print(f"{l+1} {line.rjust(10)} {''.join(combination)}")
                # print(f"{l+1}\t{line}\t" "".join(combination))
                return l+1


def dp(cur, target):
    if len(cur) > target:
        return
    for c in colors:
        dp(cur + c, target)
        
    return


total = 0
giga_string = ""
for line in problem_data.splitlines():
    giga_string += line
    buh = calculate(line)
    total += buh

print(total)
print(giga_string)
print(len(giga_string))
