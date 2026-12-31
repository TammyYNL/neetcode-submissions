class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0]*(amount+1)
        dp[0] = 1

        for coin in coins:
            cur = dp.copy()
            for total in range(1, amount+1):
                if total >= coin:
                    cur[total] += cur[total-coin]
            dp = cur
        
        return dp[amount]