from collections import deque

def solution(storage, requests):
    n = len(storage)
    m = len(storage[0])

    board = [list(row) for row in storage]
    board = [[''] * (m + 2)] + [[''] + row + [''] for row in board] + [[''] * (m + 2)]

    for req in requests:
        target = req[0]

        if len(req) == 2:
            for i in range(1, n + 1):
                for j in range(1, m + 1):
                    if board[i][j] == target:
                        board[i][j] = ''

        else:
            visited = [[False] * (m + 2) for _ in range(n + 2)]
            queue = deque([(0, 0)])
            visited[0][0] = True

            while queue:
                x, y = queue.popleft()

                for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                    nx, ny = x + dx, y + dy

                    if not (0 <= nx < n + 2 and 0 <= ny < m + 2):
                        continue

                    if visited[nx][ny]:
                        continue

                    if board[nx][ny] == '':
                        visited[nx][ny] = True
                        queue.append((nx, ny))

                    elif board[nx][ny] == target:
                        visited[nx][ny] = True
                        board[nx][ny] = ''

    answer = 0

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            if board[i][j] != '':
                answer += 1

    return answer