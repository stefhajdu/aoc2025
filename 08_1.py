import math


def load_points():
    points = []

    with open("advent_of_code_2025/08_input.txt", "r") as f:
        lines = f.readlines()

        for line in lines:
            coords = line.split(",")
            points.append((int(coords[0]), int(coords[1]), int(coords[2])))

    return points


def distance(p1, p2):
    return (
        math.sqrt((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2 + (p1[2] - p2[2]) ** 2),
        p1,
        p2,
    )


def brute_force(points):
    ln_points = len(points)

    dists = []

    for i in range(0, ln_points):
        for j in range(i + 1, ln_points):
            dist, p1, p2 = distance(points[i], points[j])

            dists.append(([p1, p2], dist))

    dists.sort(key=lambda x: x[1])
    return dists


def connect(cicuits, p1, p2):
    set1 = set2 = None

    for c in cicuits:
        if p1 in c:
            set1 = c
        if p2 in c:
            set2 = c

    if set1 is not set2:
        set1.update(set2)
        cicuits.remove(set2)


points = load_points()
sorted_pts = brute_force(points)

circuits = [{p} for p in points]

for i in range(1000):
    print(sorted_pts[i])
    ((p1, p2), _) = sorted_pts[i]
    connect(circuits, p1, p2)

# print(circuits[:10])


circuits.sort(key=lambda x: len(x), reverse=True)

print(len(circuits[0]) * len(circuits[1]) * len(circuits[2]))
