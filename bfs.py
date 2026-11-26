def bfs_shortest_path(graph: dict, start: str, goal: str) -> list | None:
    if start == goal:
        return [start]

    visited = {start}
    queue = [start]
    head = 0
    parent = {start: None}

    while head < len(queue):
        node = queue[head]
        head += 1

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node

                if neighbor == goal:
                    path = []
                    curr = goal
                    while curr is not None:
                        path.append(curr)
                        curr = parent[curr]
                    return path[::-1]

                queue.append(neighbor)

    return None


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }

    print(bfs_shortest_path(graph, "A", "F"))  # ['A', 'C', 'F']
