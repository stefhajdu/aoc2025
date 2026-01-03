sample = [
    [7, 1],
    [11, 1],
    [11, 7],
    [9, 7],
    [9, 5],
    [2, 5],
    [2, 3],
    [7, 3],
]


def load_points():
    points = []

    with open("advent_of_code_2025/09_input.txt", "r") as f:
        lines = f.readlines()

        for line in lines:
            coords = line.split(",")
            points.append((int(coords[0]), int(coords[1])))

    return points


def get_area(p1, p2):
    return (abs(p1[0] - p2[0]) + 1) * (abs(p1[1] - p2[1]) + 1)


def brute_force(samples):
    max_area = float("-inf")
    ln = len(samples)
    for i in range(ln):
        for j in range(i + 1, ln):
            area = get_area(samples[i], samples[j])

            if area > max_area:
                max_area = area

    return max_area


sample = load_points()
print(brute_force(sample))

# print(area((9, 7), (2, 5)))
# print(area((7, 1), (11, 7)))
# print(area((7, 3), (2, 3)))
# print(area((2, 5), (11, 1)))
