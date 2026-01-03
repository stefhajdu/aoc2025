import operator
from functools import reduce

ops = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "%": operator.mod,
    "^": operator.xor,
}

with open("advent_of_code_2025/06_input.txt", "r") as f:
    lines = f.readlines()

    processed_lines = []
    for ll in lines:
        processed_lines.append(ll[:-1])

    zipped = list(zip(*processed_lines))

    total_acc = 0
    curr_acc = []
    curr_opp = " "
    for it in zipped:
        if it[-1] in ops:
            curr_opp = ops[it[-1]]

        if it != (" ", " ", " ", " ", " "):
            curr_acc.append((int("".join(it[:-1]))))
        else:
            total_acc += reduce(lambda x, y: curr_opp(int(x), int(y)), curr_acc)
            curr_acc = []

    total_acc += reduce(lambda x, y: curr_opp(int(x), int(y)), curr_acc)
    print(total_acc)
