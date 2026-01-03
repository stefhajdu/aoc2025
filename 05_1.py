intervals = [(3, 5), (10, 14), (16, 20), (12, 18)]

items = [1, 5, 8, 11, 17, 32]


def binary_search(target, intervals):
    left = 0
    right = len(intervals) - 1

    while left <= right:
        mid = (left + right) // 2

        if target > intervals[mid][1]:
            left = mid + 1
        elif target < intervals[mid][0]:
            right = mid - 1
        elif target >= intervals[mid][0] and target <= intervals[mid][1]:
            return True, mid, intervals[mid]

    return False, None, None


def merge_intervals(intervals):
    intervals.sort()

    merged = [intervals[0]]
    for idx, interval in enumerate(intervals[1:]):
        prev_left = merged[-1][0]
        prev_right = merged[-1][1]

        curr_left = interval[0]
        curr_right = interval[1]

        if prev_right < curr_left:
            merged.append(interval)
        else:
            merged[-1] = (prev_left, max(prev_right, curr_right))

    return merged


with open("advent_of_code_2025/05_input.txt", "r") as f:
    lines = f.readlines()

    intervals_flag = True
    intervals = []
    items = []
    for line in lines:
        if line == "\n":
            intervals_flag = False
            continue

        if intervals_flag:
            interval_items = line.split("-")
            intervals.append((int(interval_items[0]), int(interval_items[1])))
        else:
            items.append(int(line[:-1]))


merged_intervals = merge_intervals(intervals)

fresh = 0

for item in items:
    flag, idx, interval = binary_search(item, merged_intervals)

    if flag:
        fresh += 1


print(fresh)
