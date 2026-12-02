def lcs_recursive(s1, s2, m, n):
    if m == 0 or n == 0:
        return 0
    if s1[m - 1] == s2[n - 1]:
        return 1 + lcs_recursive(s1, s2, m - 1, n - 1)
    a = lcs_recursive(s1, s2, m - 1, n)
    b = lcs_recursive(s1, s2, m, n - 1)
    return a if a > b else b


def lcs_tabulation(s1, s2):
    m, n = len(s1), len(s2)
    dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = dp[i - 1][j] if dp[i - 1][j] > dp[i][j - 1] else dp[i][j - 1]

    lcs_chars = []
    i, j = m, n
    while i > 0 and j > 0:
        if s1[i - 1] == s2[j - 1]:
            lcs_chars.append(s1[i - 1])
            i -= 1
            j -= 1
        elif dp[i - 1][j] > dp[i][j - 1]:
            i -= 1
        else:
            j -= 1

    lcs_chars.reverse()
    return dp[m][n], "".join(lcs_chars)


if __name__ == "__main__":
    str1 = "AGGTAB"
    str2 = "GXTXAYB"
    length, seq = lcs_tabulation(str1, str2)
    print("LCS Length (Recursive): ", lcs_recursive(str1, str2, len(str1), len(str2)))
    print("LCS Length (Tabulation):", length, "| Subsequence:", seq)