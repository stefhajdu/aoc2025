def pp(line, beams):
    line_ls = list(line)

    for beam in beams:
        line_ls[beam] = "|"

    print("".join(line_ls))


total = 0
with open("advent_of_code_2025/07_input.txt", "r") as f:
    lines = f.readlines()

    beam_idx = set([i for i, x in enumerate(lines[0]) if x == "S"])

    for line in lines[1:]:
        spliters = set([i for i, x in enumerate(line) if x == "^"])
        active_spliters = spliters & beam_idx
        # print(len(active_spliters))
        passthough_beams = beam_idx - active_spliters

        if len(active_spliters) != 0:
            beam_idx = [
                [ac_spliter - 1, ac_spliter + 1] for ac_spliter in active_spliters
            ]

            beam_idx = set([x for xs in beam_idx for x in xs]) | passthough_beams

        total += len(active_spliters)

        pp(line, beam_idx)

print(total)
