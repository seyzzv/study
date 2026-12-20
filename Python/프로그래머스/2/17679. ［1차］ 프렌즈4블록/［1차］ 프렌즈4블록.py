def solution(m, n, board):
    board = [list(row) for row in board]
    answer = 0

    while True:
        remove = set()

        for i in range(m - 1):
            for j in range(n - 1):
                block = board[i][j]

                if block != ' ' and block == board[i][j + 1] == board[i + 1][j] == board[i + 1][j + 1]:
                    remove.add((i, j))
                    remove.add((i, j + 1))
                    remove.add((i + 1, j))
                    remove.add((i + 1, j + 1))

        if not remove:
            break

        answer += len(remove)

        for i, j in remove:
            board[i][j] = ' '

        for j in range(n):
            empty = []

            for i in range(m - 1, -1, -1):
                if board[i][j] == ' ':
                    empty.append(i)
                elif empty:
                    target = empty.pop(0)
                    board[target][j] = board[i][j]
                    board[i][j] = ' '
                    empty.append(i)

    return answer