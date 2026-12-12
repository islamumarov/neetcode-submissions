class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0: return 0
        dp = [float('inf')] * (amount+1)
        for i in coins:
            if i <= amount:
                dp[i] = 1

        for i in range(1, amount+1):
            for j in range(0, i):
                if i-j < 0:
                    continue
                dp[i] = min(dp[i-j] + dp[j], dp[i])
        
        return  dp[amount] if dp[amount] != float('inf') else -1

