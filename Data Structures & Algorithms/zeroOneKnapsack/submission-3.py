class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        # weight : profit
        dp = {0:0}

        count = len(profit)

        for i in range(count):
            new_dp = {}
            for w, p in dp.items():
                # include
                new_weight = w + weight[i]
                new_profit = p + profit[i]
                if new_weight <= capacity:
                    new_dp[new_weight] = max(new_dp.get(new_weight, 0), new_profit)
                # not include
                new_dp[w] = max(new_dp.get(w, 0), p)
            dp = new_dp

        maxProfit = 0
        for p in dp.values():
            maxProfit = max(maxProfit, p)

        return maxProfit
        