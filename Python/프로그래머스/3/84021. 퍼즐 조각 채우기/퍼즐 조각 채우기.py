from collections import deque

def solution(game_board, table):
    n = len(game_board)
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def get_shapes(board, target):
        visited = [[False] * n for _ in range(n)]
        shapes = []

        for i in range(n):
            for j in range(n):
                if board[i][j] != target or visited[i][j]:
                    continue

                queue = deque([(i, j)])
                visited[i][j] = True
                shape = []

                while queue:
                    x, y = queue.popleft()
                    shape.append((x, y))

                    for dx, dy in directions:
                        nx, ny = x + dx, y + dy

                        if 0 <= nx < n and 0 <= ny < n:
                            if board[nx][ny] == target and not visited[nx][ny]:
                                visited[nx][ny] = True
                                queue.append((nx, ny))

                min_x = min(x for x, y in shape)
                min_y = min(y for x, y in shape)

                shape = [(x - min_x, y - min_y) for x, y in shape]
                shapes.append(shape)

        return shapes

    def rotate(shape):
        rotated = [(y, -x) for x, y in shape]

        min_x = min(x for x, y in rotated)
        min_y = min(y for x, y in rotated)

        return sorted((x - min_x, y - min_y) for x, y in rotated)

    blanks = get_shapes(game_board, 0)
    blocks = get_shapes(table, 1)

    used = [False] * len(blocks)
    answer = 0

    for blank in blanks:
        blank = sorted(blank)

        for i in range(len(blocks)):
            if used[i]:
                continue

            block = sorted(blocks[i])

            for _ in range(4):
                if blank == block:
                    answer += len(blank)
                    used[i] = True
                    break

                block = rotate(block)

            if used[i]:
                break

    return answer