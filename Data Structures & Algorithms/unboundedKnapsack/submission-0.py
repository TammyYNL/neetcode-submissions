class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # dp[w] = max profit 
        dp = {}
        
        dp = {0:0}

        for w, p in zip(weight, profit):
            new_dp = dp.copy()
            for cur_weight, cur_profit in dp.items():
                new_weight = cur_weight + w
                new_profit = cur_profit + p
                while new_weight <= capacity:
                    new_dp[new_weight] = max(new_dp.get(new_weight,0), new_profit)
                    new_weight += w
                    new_profit += p
            dp = new_dp

        return max(dp.values())