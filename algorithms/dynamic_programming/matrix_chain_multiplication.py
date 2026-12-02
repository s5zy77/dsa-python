def mcm_recursive(p, i, j):
    if i == j:
        return 0
    min_ops = 10**12
    for k in range(i, j):
        cost = (
            mcm_recursive(p, i, k)
            + mcm_recursive(p, k + 1, j)
            + p[i - 1] * p[k] * p[j]
        )
        if cost < min_ops:
            min_ops = cost
    return min_ops


def mcm_tabulation(p):
    n = len(p)
    dp = [[0 for _ in range(n)] for _ in range(n)]

    for length in range(2, n):
        for i in range(1, n - length + 1):
            j = i + length - 1
            dp[i][j] = 10**12
            for k in range(i, j):
                cost = dp[i][k] + dp[k + 1][j] + p[i - 1] * p[k] * p[j]
                if cost < dp[i][j]:
                    dp[i][j] = cost

    return dp[1][n - 1]


if __name__ == "__main__":
    dims = [40, 20, 30, 10, 30]
    print("MCM Min Multiplications (Recursive): ", mcm_recursive(dims, 1, len(dims) - 1))
    print("MCM Min Multiplications (Tabulation):", mcm_tabulation(dims))