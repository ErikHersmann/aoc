from helper import problem_data


def part_1(seed, start, length):
    ptr = 0
    while len(seed) < start + length:
        extension = seed[ptr : ptr + ptr + 1]
        rev = extension[::-1]
        seed += rev
        ptr += 1
    return seed[start - 1 : start - 1 + length]


def part_2(seed, start, length):
    # Start looking for source range mapping indices
    # Once our source range would map into something map_start+length that is bigger than [third] start
    # We keep on collecting source ranges
    # Once our map_start+length > [third] start + length we are done
    # We now should have computable source ranges, that can be stitched together into [third]
    # Finally we reverse [third] and get out [fourth]
    current_length = len(seed)
    i = 0
    right = (0, 0)
    while right[1] < start + length:
        current_length += i + 1
        left = (i, i + i)
        right = (current_length - i, current_length)
        i += 1
    # TODO: Make this an iterative process with stitching and cutting down the target range and source range
    offset = start - right[0]
    # to get the offset-th character in the target map we need the [left[0] + (left[1]-left[0]) - offset]-th character
    # print(left, right)
    return part_1(seed, left[0], left[1] - left[0])[::-1][
        start - right[0] - 2 : start - right[0] + length - 2
    ]


problem_data = problem_data.splitlines()
seed = problem_data[0].split(": ")[1]
start = int(problem_data[1].split(": ")[1])
length = int(problem_data[2].split(": ")[1])
print(f"Part 1: {part_1(seed, start, length)}")
print(f"Part 2: {part_2(seed, start + 100000000000000, length)}")
