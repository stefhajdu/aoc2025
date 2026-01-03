from itertools import combinations


def run():
    with open("advent_of_code_2025/10_input.txt", "r") as f:
        lines = f.readlines()

        total_presses = 0
        for line in lines:
            indicators, buttons, _ = parse_input(line)
            total_presses += press_buttons(indicators, buttons)

        return total_presses


def parse_input(line):
    line_ls = line.split()

    indicators = set([i for i, char in enumerate(line_ls[0][1:-1]) if char == "#"])
    joltages = [int(i) for i in line_ls[-1][1:-1].split(",")]
    buttons = [set(map(int, btn[1:-1].split(","))) for btn in line_ls[1:-1]]

    return indicators, buttons, joltages


def press_buttons(indicators, buttons):
    for i in range(len(buttons) + 1):
        combos = list(combinations(buttons, i))
        for combo in combos:
            pattern = set()
            for btn in combo:
                pattern ^= btn

            if pattern == indicators:
                return i


print(run())
