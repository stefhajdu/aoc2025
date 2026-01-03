from collections import deque


def parse_graph():
    graph = {}
    with open("advent_of_code_2025/11_input.txt", "r") as f:
        lines = f.readlines()

        for line in lines:
            vertices = line.split(":")
            graph[vertices[0]] = vertices[1].split()

    return graph


cnt = 0


def dfs_recursive(
    tree,
    node,
):
    if node == "out":
        global cnt
        cnt += 1

    for child in tree.get(node, []):
        dfs_recursive(tree, child)


def num_paths(graph, start, end):
    if start == end:
        return 1

    return sum(num_paths(graph, neighbor, end) for neighbor in graph.get(start, []))


def run():
    graph = parse_graph()

    _ = dfs_recursive(graph, "svr")
    return cnt


print(run())
