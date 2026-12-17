def dfs_iterative(graph, start):
    visited = set()
    stack = [start]

    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            visited.add(vertex)
            print(vertex, end=" ")
            for neighbor in reversed(graph[vertex]):
                if neighbor not in visited:
                    stack.append(neighbor)


if __name__ == "__main__":
    g = [
        [1, 2],
        [0, 3, 4],
        [0, 5],
        [1],
        [1, 5],
        [2, 4],
    ]
    dfs_iterative(g, 0)
    print()
