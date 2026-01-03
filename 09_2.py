from shapely import Polygon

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


def get_rect_points(p1, p2):
    min_x, max_x = min(p1[0], p2[0]), max(p1[0], p2[0])
    min_y, max_y = min(p1[1], p2[1]), max(p1[1], p2[1])

    return [[min_x, min_y], [min_x, max_y], [max_x, max_y], [max_x, min_y]]


def brute_force(samples):
    max_area = float("-inf")
    polygon = Polygon(sample)
    ln = len(samples)

    for i in range(ln):
        for j in range(i + 1, ln):
            pts = get_rect_points(samples[i], samples[j])

            rect_poly = Polygon(pts)

            if rect_poly.within(polygon):
                area = get_area(samples[i], samples[j])
                if area > max_area:
                    max_area = area

    return max_area


sample = load_points()
print(brute_force(sample))
