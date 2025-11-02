def count_ways(n, m, coins=[1, 2, 3, 5]):
    dp = [[0]*(n+1) for _ in range(m+1)]
    dp[0][0] = 1  

    for i in range(1, m+1):
        for s in range(n+1):
            for coin in coins:
                if s - coin >= 0:
                    dp[i][s] += dp[i-1][s-coin]
    return dp[m][n]


n = 100
m = 74
print(f"Кількість способів видати {n} копійок {m} монетами:", count_ways(n, m))