from functools import lru_cache

with open("advent_of_code_2025/07_input.txt", "r") as f:
    lines = f.readlines()


beam_idx = lines[0].index("S")

start_row = 0
start_col = beam_idx


@lru_cache
def traverse(start_row, start_col):
    if start_row == len(lines):
        return 1

    if lines[start_row][start_col] == "^":
        return traverse(start_row + 1, start_col - 1) + traverse(
            start_row + 1, start_col + 1
        )
    else:
        return traverse(start_row + 1, start_col)


print(traverse(start_row, start_col))
