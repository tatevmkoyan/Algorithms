def shortest_paths(num_vertices, edges, start):
    dist = [float("inf")] * num_vertices
    prev = [None] * num_vertices
    dist[start] = 0

    def update(u, v, length):
        if dist[u] != float("inf") and dist[u] + length < dist[v]:
            dist[v] = dist[u] + length
            prev[v] = u

    for _ in range(num_vertices - 1):
        for u, v, length in edges:
            update(u, v, length)

    return dist, prev


if __name__ == "__main__":
    edges = [
        (0, 1, 6),
        (0, 2, 7),
        (1, 2, 8),
        (1, 3, 5),
        (1, 4, -4),
        (2, 3, -3),
        (2, 4, 9),
        (3, 1, -2),
        (4, 0, 2),
        (4, 3, 7),
    ]

    distances, predecessors = shortest_paths(5, edges, 0)
    print("Distances from 0:", distances)
    print("Previous nodes:", predecessors)
