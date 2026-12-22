class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # amount: min count
        dp = {0:0}

        for coin in coins:
            new_dp = dp.copy()
            for cur_amount in range(coin, amount+1):
                pre_amount = cur_amount - coin
                
                if pre_amount in new_dp:
                    new_dp[cur_amount] = min(new_dp[pre_amount] + 1, new_dp.get(cur_amount, float("inf")))
            dp = new_dp

        return dp.get(amount, -1)