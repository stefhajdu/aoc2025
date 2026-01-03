from functools import cache


def parse_graph():
    graph = {}
    with open("advent_of_code_2025/11_input.txt", "r") as f:
        lines = f.readlines()

        for line in lines:
            vertices = line.split(":")
            graph[vertices[0]] = vertices[1].split()

    return graph


def dfs_wrap(graph, start, stops):
    @cache
    def dfs(
        node,
        stops,
    ):
        if node == "out":
            return 1 if stops == 0 else 0

        if node in ["dac", "fft"]:
            stops = stops - 1

        return sum(dfs(child, stops) for child in graph.get(node, []))

    return dfs(start, stops)


def run():
    graph = parse_graph()
    return dfs_wrap(graph, "svr", 2)


print(run())
