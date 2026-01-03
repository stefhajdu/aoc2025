# input = "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"

with open("advent_of_code_2025/02_input.txt", "r") as f:
    input = f.readlines()[0]
    ranges = input.split(",")

    res = 0
    for _range in ranges:
        lr = _range.split("-")
        l = int(lr[0])
        r = int(lr[1])

        i = l
        while i <= r:
            seq = str(i)

            if (seq + seq).index(seq, 1) < len(seq):
                res += i

            i += 1

    print(res)
