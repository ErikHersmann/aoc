from helper import problem_data, throw
from collections import defaultdict
from copy import deepcopy

ats = defaultdict(tuple)
froms = defaultdict(tuple)
betweens = defaultdict(tuple)
extended_betweens = defaultdict(tuple)

for line in problem_data.splitlines():
    if "from" in line:
        left, right = line.split(" is ")
        rights = right.split(" from ")
        middle = tuple(map(int, rights[0].split(",")))
        froms[left] = (middle, rights[1])
        froms[rights[1]] = tuple([tuple([-middle[0], -middle[1]]), left])
    elif "between" in line:
        left, right = line.split(" is between ")
        rights = right.split(" and ")
        betweens[left] = tuple(rights)
        extended_betweens[rights[0]] = tuple([rights[1], left])
        extended_betweens[rights[1]] = tuple([rights[0], left])
    elif "at" in line:
        left, right = line.split(" is at ")
        rights = map(int, right.split(","))
        ats[left] = tuple(rights)
    else:
        throw()

equal_nodes = defaultdict(list)

while "X" not in ats:
    from_keys = deepcopy(list(froms.keys()))
    duplicate_check = defaultdict(list)
    for from_key in from_keys:
        coords, target = froms[from_key]
        duplicate_check[(coords, target)].append(from_key)
        if target in ats:
            x, y = ats[target]
            value = (x + coords[0], y + coords[1])
            ats[from_key] = value
            froms.pop(from_key)
    for key, origin_nodes in duplicate_check.items():
        if len(origin_nodes) > 1:
            for origin_node in origin_nodes:
                temp = deepcopy(origin_nodes)
                temp.remove(origin_node)
                equal_nodes[origin_node].extend(list(temp))
    # Duplicate from check here, add those to an equals list
    between_keys = deepcopy(list(betweens.keys()))
    duplicate_check = defaultdict(list)
    for between_key in between_keys:
        first, second = betweens[between_key]
        duplicate_check[(first, second)].append(between_key)
        if first in ats and second in ats:
            first = ats[first]
            second = ats[second]
            value = (
                (first[0] + second[0]) // 2,
                (first[1] + second[1]) // 2,
            )
            ats[between_key] = value
            betweens.pop(between_key)
    for key, origin_nodes in duplicate_check.items():
        if len(origin_nodes) > 1:
            for origin_node in origin_nodes:
                temp = deepcopy(origin_nodes)
                temp.remove(origin_node)
                assert type(equal_nodes[origin_node]) != type(set), equal_nodes[origin_node]
                equal_nodes[origin_node].extend(list(temp))

    # Duplicate between check here

    extended_between_keys = deepcopy(list(extended_betweens.keys()))
    for extended_between_key in extended_between_keys:
        first, second = extended_betweens[extended_between_key]
        if first in ats and second in ats:
            first = ats[first]
            second = ats[second]
            value = (
                first[0] + 2 * (second[0] - first[0]),
                first[1] + 2 * (second[1] - first[1]),
            )
            ats[extended_between_key] = value
            extended_betweens.pop(extended_between_key)

    pass
    for left in equal_nodes:
        for right in equal_nodes[left]:
            if left in froms:
                froms[right] = froms[left]
            elif right in froms:
                froms[left] = froms[right]

            if left in betweens:
                betweens[right] = betweens[left]
            elif right in betweens:
                betweens[left] = betweens[right]

            if left in extended_betweens:
                extended_betweens[right] = extended_betweens[left]
            elif right in extended_betweens:
                extended_betweens[left] = extended_betweens[right]
    
    print(len(ats), len(froms), len(betweens), len(extended_betweens))


print(",".join([str(x) for x in ats["SHOVEL"]]))
print(",".join([str(x) for x in ats["X"]]))
