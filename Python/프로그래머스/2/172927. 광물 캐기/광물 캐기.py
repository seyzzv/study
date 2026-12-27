from functools import lru_cache

def solution(picks, minerals):
    fatigue = {
        "diamond": [1, 5, 25],
        "iron": [1, 1, 5],
        "stone": [1, 1, 1]
    }

    groups = []

    for i in range(0, len(minerals), 5):
        group = minerals[i:i+5]
        costs = [0, 0, 0]

        for mineral in group:
            for j in range(3):
                costs[j] += fatigue[mineral][j]

        groups.append(costs)

    @lru_cache(None)
    def dfs(idx, dia, iron, stone):
        if idx == len(groups):
            return 0

        if dia + iron + stone == 0:
            return 0

        result = float('inf')

        if dia > 0:
            result = min(
                result,
                groups[idx][0] + dfs(idx+1, dia-1, iron, stone)
            )

        if iron > 0:
            result = min(
                result,
                groups[idx][1] + dfs(idx+1, dia, iron-1, stone)
            )

        if stone > 0:
            result = min(
                result,
                groups[idx][2] + dfs(idx+1, dia, iron, stone-1)
            )

        return result

    return dfs(0, picks[0], picks[1], picks[2])