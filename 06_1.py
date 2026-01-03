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
        processed_lines.append(ll.split())

    zipped = list(zip(*processed_lines))

    totals = []

    for task in zipped:
        opp = ops[task[-1]]
        totals.append(reduce(lambda x, y: opp(int(x), int(y)), task[:-1]))

    print((totals))
