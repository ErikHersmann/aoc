from helper import problem_data, maxsize
from math import prod
from collections import defaultdict
from itertools import product
from sys import setrecursionlimit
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
exec(source_code, globals(), loc)
print(loc["acc"])



# Work backwards for part 2:
# We gain a degree of freedom at every if statement else we just execute the code

accs = [2026]
src = s[::-1]
for line in src:
    if "if" not in line:
        line = line.split("= ")[1].strip().split()
        # - - -
        # -a - -b
        # b - a
        
        # + - -
        # a - -b
        # a + b
        
        # + - +
        # a - b
        # a - b
        
        # - + -
        # -a + -b
        # -a - b
        
        # + + -
        # a + -b
        # a - b
        
        # + + +
        # a + b
        # a + b
        if line[1] == "-":
            for acc in accs:
                acc 
                pass
            pass
        else:
            pass
    
    pass