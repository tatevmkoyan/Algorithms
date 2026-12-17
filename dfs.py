def DFS(graph, vertex, visited):
    visited.add(vertex)
    print(vertex, end=" ")
    for neighbor in graph[vertex]:
        if neighbor not in visited:
            DFS(graph, neighbor, visited)


if __name__ == "__main__":
    g = [
        [(1, 1), (2, 1)],
        [(0, 1), (3, 1), (4, 1)],
        [(0, 1), (5, 1)],
        [(1, 1)],
        [(1, 1), (5, 1)],
        [(2, 1), (4, 1)],
    ]
    # Convert weighted adjacency list `g` to plain neighbor lists for `DFS`
    adj = [[neighbor for neighbor, _weight in edges] for edges in g]
    visited = set()

    DFS(adj, 0, visited)
    print()
    print(visited)
