from helper import problem_data


def calculate(line):
    pattern = ["?"]
    while True:
        p_idx = 0
        for c in line:
            if pattern[p_idx] == "?":
                pattern[p_idx] = c
            elif pattern[p_idx] != c != "?":
                pattern = ["?" for _ in range(len(pattern) + 1)]
                break
            p_idx = (p_idx + 1) % len(pattern)
        else:
            return len(pattern)


print(f"Part 1: {sum([calculate(line) for line in problem_data.splitlines()])}")
print(f"Part 2: {calculate(problem_data.replace("\n", ""))}")
