class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        INF = amount + 1                          # bigger than any real answer
        dp = [0] + [INF] * amount                 # dp[0] = 0, others unknown
        for a in range(1, amount + 1):            # 1..6
            for c in coins:                       # try each coin as the LAST one
                if c <= a:
                    dp[a] = min(dp[a], dp[a - c] + 1)   # dp[6]: dp[3] + 1 = 2
        return dp[amount] if dp[amount] != INF else -1