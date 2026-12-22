def solution(board):
    answer = 0
    rows = len(board)
    cols = len(board[0])

    for i in range(rows):
        for j in range(cols):
            if board[i][j] == 1:
                if i > 0 and j > 0:
                    board[i][j] = min(
                        board[i-1][j],
                        board[i][j-1],
                        board[i-1][j-1]
                    ) + 1

                answer = max(answer, board[i][j])

    return answer ** 2