import heapq


def dijkstra(graph, start):
    # graph[u] = list of (v, weight) pairs
    n = len(graph)
    dist = [float("inf")] * n
    prev = [None] * n
    dist[start] = 0

    # Min-heap storing (current_dist, vertex)
    heap = [(0, start)]

    while heap:
        current_dist, u = heapq.heappop(heap)

        # Skip outdated entries pushed before a shorter path was found
        if current_dist > dist[u]:
            continue

        for v, weight in graph[u]:
            new_dist = dist[u] + weight
            if new_dist < dist[v]:
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, prev


if __name__ == "__main__":
    g = [
        [(1, 4), (2, 1)],
        [(3, 1)],
        [(1, 2), (3, 5)],
        [],
    ]
    distances, predecessors = dijkstra(g, 0)
    print("Distances from 0:", distances)
    print("Previous nodes:", predecessors)
