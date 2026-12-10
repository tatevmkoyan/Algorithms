def dfs(g, at, visited, order):
    if visited[at]:
        return
    visited[at] = True
    order.append(at)
    for nxt, _ in g[at]:
        dfs(g, nxt, visited, order)


if __name__ == "__main__":
    g = [
        [(1, 1), (2, 1)],
        [(0, 1), (3, 1), (4, 1)],
        [(0, 1), (5, 1)],
        [(1, 1)],
        [(1, 1), (5, 1)],
        [(2, 1), (4, 1)],
    ]
    visited = [False] * len(g)
    order = []
    dfs(g, 0, visited, order)
    print(visited)
    print(order)
