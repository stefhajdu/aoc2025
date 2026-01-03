def get_seq(input, k):
    removals = len(input) - k

    stack = [input[0]]

    for char in input[1:]:
        if stack[-1] >= char:
            stack.append(char)
        elif stack[-1] < char and removals > 0:
            _ = stack.pop()
            removals -= 1
            while len(stack) > 0 and removals > 0:
                if stack[-1] < char:
                    _ = stack.pop()
                    removals -= 1
                else:
                    break
            stack.append(char)
        elif removals == 0:
            stack.append(char)

    return int("".join(stack[:k]))


with open("advent_of_code_2025/03_input.txt", "r") as f:
    lines = f.readlines()

    res = 0
    for bank in lines:
        num = get_seq(bank[:-1], 12)
        print(num)
        print("----------")

        res += num

    print("---")
    print(res)
