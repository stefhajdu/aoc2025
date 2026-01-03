def pp(grid):
    for i in range(0, len(grid)):
        print(grid[i])
    print("\n")


input = [
    list("..@@.@@@@."),
    list("@@@.@.@.@@"),
    list("@@@@@.@.@@"),
    list("@.@@@@..@."),
    list("@@.@@@@.@@"),
    list(".@@@@@@@.@"),
    list(".@.@.@.@@@"),
    list("@.@@@.@@@@"),
    list(".@@@@@@@@."),
    list("@.@.@@@.@."),
]

# with open("advent_of_code_2025/04_input.txt", "r") as f:
#     lines = f.readlines()

#     for line in lines:
#         input.append(list(line[:-1]))


m = len(input)
n = len(input[0])


def get_valid_neighbours(m, n, i, j):
    neighbours = []

    neighbours.append((i - 1, j - 1))
    neighbours.append((i, j - 1))
    neighbours.append((i + 1, j - 1))
    neighbours.append((i - 1, j))
    neighbours.append((i + 1, j))
    neighbours.append((i - 1, j + 1))
    neighbours.append((i, j + 1))
    neighbours.append((i + 1, j + 1))

    return list(
        filter(
            lambda neighbour: neighbour[0] >= 0
            and neighbour[0] < m
            and neighbour[1] >= 0
            and neighbour[1] < n,
            neighbours,
        )
    )


pp(input)
res = 0
for i in range(m):
    for j in range(n):
        if input[i][j] == "@":
            neighbours = get_valid_neighbours(m, n, i, j)

            n_cnt = 0
            for nn in neighbours:
                if input[nn[0]][nn[1]] == "@":
                    n_cnt += 1

            if n_cnt < 4:
                res += 1

print("---")
print(res)
