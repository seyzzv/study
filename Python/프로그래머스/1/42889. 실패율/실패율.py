def solution(N, stages):
    answer = []
    total = len(stages)

    for i in range(1, N + 1):
        count = stages.count(i)

        if total == 0:
            failure_rate = 0
        else:
            failure_rate = count / total

        answer.append((i, failure_rate))
        total -= count

    answer.sort(key=lambda x: (-x[1], x[0]))

    return [x[0] for x in answer]