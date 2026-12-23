def solution(strs, t):
    INF = float('inf')
    dp = [INF] * (len(t) + 1)
    dp[0] = 0

    for i in range(len(t)):
        if dp[i] == INF:
            continue

        for s in strs:
            length = len(s)

            if t[i:i + length] == s:
                dp[i + length] = min(dp[i + length], dp[i] + 1)

    return dp[len(t)] if dp[len(t)] != INF else -1