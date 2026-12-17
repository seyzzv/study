def solution(grid):
    n = len(grid)
    m = len(grid[0])

    UP, RIGHT, DOWN, LEFT = range(4)

    dirs = [
        (-1, 0),
        (0, 1),
        (1, 0),
        (0, -1)
    ]

    linkable = [
        [(2, UP), (3, UP), (6, RIGHT), (7, LEFT)],
        [(1, RIGHT), (3, RIGHT), (4, UP), (7, DOWN)],
        [(2, DOWN), (3, DOWN), (4, LEFT), (5, RIGHT)],
        [(1, LEFT), (3, LEFT), (5, UP), (6, DOWN)]
    ]

    visited = [
        [grid[i][j] not in (0, -1) for j in range(m)]
        for i in range(n)
    ]

    visit_count = sum(
        visited[i][j]
        for i in range(n)
        for j in range(m)
    )

    cross_count = sum(
        2
        for row in grid
        for rail in row
        if rail == 3
    )

    dest_dir = RIGHT if grid[n - 1][m - 1] == 1 else DOWN

    answer = 0

    def dfs(r, c, direction, cross, visit):
        nonlocal answer

        if not (0 <= r < n and 0 <= c < m):
            return

        prev_visit = visited[r][c]

        if prev_visit:
            visited[r][c] = False
            visit -= 1

        if (r, c) == (n - 1, m - 1):
            if direction == dest_dir and cross == 0 and visit == 0:
                answer += 1
                visited[r][c] = prev_visit
                return

        rail = grid[r][c]

        if rail == 0:
            for new_rail, next_dir in linkable[direction]:
                grid[r][c] = new_rail

                dr, dc = dirs[next_dir]
                next_cross = cross + (1 if new_rail == 3 else 0)

                dfs(r + dr, c + dc, next_dir, next_cross, visit)

                grid[r][c] = 0

        elif rail != -1:
            for candidate, next_dir in linkable[direction]:
                if rail == candidate:
                    dr, dc = dirs[next_dir]
                    next_cross = cross - (1 if rail == 3 else 0)

                    dfs(r + dr, c + dc, next_dir, next_cross, visit)
                    break

        visited[r][c] = prev_visit

    dfs(0, 0, RIGHT, cross_count, visit_count)

    return answer