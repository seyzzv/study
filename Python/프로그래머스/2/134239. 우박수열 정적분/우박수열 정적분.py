def solution(k, ranges):
    answer = []
    heights = [k]

    while k != 1:
        if k % 2 == 0:
            k //= 2
        else:
            k = k * 3 + 1

        heights.append(k)

    n = len(heights) - 1

    areas = [0]

    for i in range(n):
        area = (heights[i] + heights[i + 1]) / 2
        areas.append(areas[-1] + area)

    for a, b in ranges:
        end = n + b

        if a > end:
            answer.append(-1.0)
        else:
            answer.append(areas[end] - areas[a])

    return answer