def bfs_grid(grid, start, end):
    rows = len(grid)
    cols = len(grid[0])
    sr, sc = start
    er, ec = end

    if grid[sr][sc] == "#" or grid[er][ec] == "#":
        return []

    visited = [[False] * cols for _ in range(rows)]
    parent = [[None] * cols for _ in range(rows)]

    # Վերև, ներքև, աջ, ձախ
    dirs = [(-1, 0), (1, 0), (0, 1), (0, -1)]

    queue = [(sr, sc)]
    head = 0
    visited[sr][sc] = True

    while head < len(queue):
        r, c = queue[head]
        head += 1

        if (r, c) == (er, ec):
            break

        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc

            if 0 <= nr < rows and 0 <= nc < cols:
                if not visited[nr][nc] and grid[nr][nc] != "#":
                    visited[nr][nc] = True
                    parent[nr][nc] = (r, c)
                    queue.append((nr, nc))

    if not visited[er][ec]:
        return []

    path = []
    curr = (er, ec)
    while curr is not None:
        path.append(curr)
        r, c = curr
        curr = parent[r][c]

    path.reverse()
    return path


if __name__ == "__main__":
    # '.' — անցանելի բջիջ, '#' — պատ / խոչընդոտ
    grid = [
        [".", ".", ".", "#", "."],
        [".", "#", ".", ".", "."],
        [".", "#", ".", "#", "."],
        [".", ".", ".", "#", "."],
        ["#", ".", ".", ".", "."],
    ]

    start = (0, 0)
    end = (4, 4)
    path = bfs_grid(grid, start, end)

    print("Shortest path:", path)
    if path:
        print("Steps:", len(path) - 1)
