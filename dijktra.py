import heapq
import math

def dijkstra(g, n, s):
    vis = [False] * n
    prev = [None] * n
    dist = [math.inf] * n
    dist[s] = 0

    pq = [(0, s)] 

    while pq:
        min_value, index = heapq.heappop(pq)
        vis[index] = True
        if dist[index] < min_value:
            continue

        for to, cost in g[index]:
            if vis[to]:
                continue
            new_dist = dist[index] + cost
            if new_dist < dist[to]:
                prev[to] = index
                dist[to] = new_dist
                heapq.heappush(pq, (new_dist, to))

    return dist, prev


def find_shortest_path(g, n, s, e):
    dist, prev = dijkstra(g, n, s)
    path = []
    if dist[e] == math.inf:
        return path

    at = e
    while at is not None:
        path.append(at)
        at = prev[at]

    path.reverse()
    return path


if __name__ == "__main__":
    n = 6
    g = [
        [(1, 4), (2, 2)],
        [(2, 5), (3, 10)],
        [(4, 3)],
        [(5, 11)],
        [(3, 4)],
        [],
    ]
    start, end = 0, 5
    distances, previous = dijkstra(g, n, start)
    shortest_path = find_shortest_path(g, n, start, end)

    print("Distances from", start, ":", distances)
    print("Previous array:", previous)
    print(f"Shortest path from {start} to {end}:", shortest_path)
