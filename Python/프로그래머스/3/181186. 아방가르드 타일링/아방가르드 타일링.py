def solution(n):
    MOD = 1_000_000_007

    dp = [0] * (n + 1)

    initial = [1, 1, 3, 10, 23, 62]

    for i in range(min(n + 1, 6)):
        dp[i] = initial[i]

    for i in range(6, n + 1):
        dp[i] = (
            dp[i - 1]
            + 2 * dp[i - 2]
            + 6 * dp[i - 3]
            + dp[i - 4]
            - dp[i - 6]
        ) % MOD

    return dp[n]