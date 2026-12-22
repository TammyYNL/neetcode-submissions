class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # amount: min count
        dp = {0:0}

        for coin in coins:
            for cur_amount in range(coin, amount+1):
                pre_amount = cur_amount - coin
                
                if pre_amount in dp:
                    dp[cur_amount] = min(dp[pre_amount] + 1, dp.get(cur_amount, float("inf")))

        return dp.get(amount, -1)