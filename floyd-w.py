def floyd_warshall(num_vertices, edges):
    inf = float("inf")
    dist = [[inf] * num_vertices for _ in range(num_vertices)]

    for v in range(num_vertices):
        dist[v][v] = 0

    for u, v, weight in edges:
        dist[u][v] = min(dist[u][v], weight)

    for k in range(num_vertices):
        for i in range(num_vertices):
            for j in range(num_vertices):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    return dist


if __name__ == "__main__":
    edges = [
        (0, 2, -2),
        (1, 0, 4),
        (1, 2, 3),
        (2, 3, 2),
        (3, 1, -1),
    ]

    shortest_matrix = floyd_warshall(4, edges)

    print("All-pairs shortest distances:")
    for row in shortest_matrix:
        print(row)
