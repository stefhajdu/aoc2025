from pulp import COIN_CMD, LpMinimize, LpProblem, LpVariable, lpSum


def run():
    with open("advent_of_code_2025/10_input.txt", "r") as f:
        lines = f.readlines()

        total_presses = 0
        for line in lines:
            _, buttons, joltages = parse_input(line)
            button_vectors = button_wiring_to_vector(buttons, len(joltages))

            total_presses += configure_joltages(button_vectors, joltages)

        return total_presses


def button_wiring_to_vector(button_wirings, length: int):
    button_vectors = []
    for button in button_wirings:
        bitmask = [0] * length
        for bit in button:
            bitmask[bit] = 1
        button_vectors.append(bitmask)

    return button_vectors


def configure_joltages(vectors, target):
    problem = LpProblem("configure_joltages", LpMinimize)

    variables = [
        LpVariable(f"x_{i}", lowBound=0, cat="Integer") for i, _ in enumerate(vectors)
    ]

    problem += lpSum(variables)

    for i in range(len(target)):
        problem += (
            lpSum(vectors[j][i] * variables[j] for j in range(len(vectors)))
            == target[i]
        )

    problem.solve(COIN_CMD("configure_joltages"))

    return sum([int(var.value()) for var in variables])


def parse_input(line):
    line_ls = line.split()

    indicators = set([i for i, char in enumerate(line_ls[0][1:-1]) if char == "#"])
    joltages = [int(i) for i in line_ls[-1][1:-1].split(",")]
    buttons = [tuple(map(int, btn[1:-1].split(","))) for btn in line_ls[1:-1]]

    return indicators, buttons, joltages


print(run())
