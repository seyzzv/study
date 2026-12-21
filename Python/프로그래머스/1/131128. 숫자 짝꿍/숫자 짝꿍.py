def solution(X, Y):
    count_x = [0] * 10
    count_y = [0] * 10

    for ch in X:
        count_x[int(ch)] += 1

    for ch in Y:
        count_y[int(ch)] += 1

    answer = []

    for i in range(9, -1, -1):
        count = min(count_x[i], count_y[i])
        answer.append(str(i) * count)

    result = ''.join(answer)

    if not result:
        return "-1"

    if result[0] == '0':
        return "0"

    return result