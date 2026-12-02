def knapsack_recursive(W, weights, values, n):
    if n == 0 or W == 0:
        return 0
    if weights[n - 1] > W:
        return knapsack_recursive(W, weights, values, n - 1)
    include = values[n - 1] + knapsack_recursive(W - weights[n - 1], weights, values, n - 1)
    exclude = knapsack_recursive(W, weights, values, n - 1)
    return include if include > exclude else exclude


def knapsack_tabulation(W, weights, values, n):
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if weights[i - 1] <= w:
                inc = values[i - 1] + dp[i - 1][w - weights[i - 1]]
                exc = dp[i - 1][w]
                dp[i][w] = inc if inc > exc else exc
            else:
                dp[i][w] = dp[i - 1][w]
    return dp[n][W]


if __name__ == "__main__":
    vals = [60, 100, 120]
    wts = [10, 20, 30]
    cap = 50
    print("0/1 Knapsack (Recursive): ", knapsack_recursive(cap, wts, vals, len(vals)))
    print("0/1 Knapsack (Tabulation):", knapsack_tabulation(cap, wts, vals, len(vals)))