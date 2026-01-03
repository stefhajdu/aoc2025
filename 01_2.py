input = [
    "L68",
    "L30",
    "R48",
    "L5",
    "R60",
    "L55",
    "L1",
    "L99",
    "R14",
    "L82",
]


def bellow_0(dial):
    return 100 - ((dial * -1) % 100)


def above_100(dial):
    return dial % 100


def count_dial(dial, command):
    direction = command[0]
    value = int(command[1:])

    zeros = 0
    if value > 100:
        zeros += value // 100
        value = value % 100

    if direction == "L":
        if value > dial and dial != 0:
            zeros += 1

        dial = dial - value
        if dial < 0:
            dial = bellow_0(dial)
    else:
        dial = dial + value
        if dial > 100:
            dial = above_100(dial)
            zeros += 1

    if dial == 100:
        dial = 0

    return dial, zeros


dial = 50
cnt_res = 0
for command in input:
    dial, zeros = count_dial(dial, command)

    if dial == 0:
        cnt_res += 1

    cnt_res += zeros

    print(dial)

print("----")


dial = 50
cnt_res = 0
with open("advent_of_code_2025/01_input.txt", "r") as f:
    lines = f.readlines()

    for command in lines:
        dial, zeros = count_dial(dial, command)
        if dial == 0:
            cnt_res += 1
        cnt_res += zeros

print(cnt_res)
