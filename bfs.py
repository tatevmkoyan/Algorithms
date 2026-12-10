def bfs(g, start, end):
    visited = [False] * len(g)
    parent = [None] * len(g)

    queue = [start]
    head = 0
    visited[start] = True

    while head < len(queue):
        at = queue[head]
        head += 1

        if at == end:
            break

        for nxt in g[at]:
            if not visited[nxt]:
                visited[nxt] = True
                parent[nxt] = at
                queue.append(nxt)

    if not visited[end]:
        return []

    path = []
    curr = end
    while curr is not None:
        path.append(curr)
        curr = parent[curr]

    path.reverse()
    return path


if __name__ == "__main__":
    g = [
        [1, 2],
        [0, 3, 4],
        [0, 5],
        [1],
        [1, 5],
        [2, 4],
    ]
    path = bfs(g, 0, 5)
    print(path)
