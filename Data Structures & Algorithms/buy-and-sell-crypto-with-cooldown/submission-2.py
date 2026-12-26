from functools import cache
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        @cache
        def dfs(day, holding):
            if day >= n:
                return 0

            money = 0

            if holding:
                # sell
                money = max(money, prices[day] + dfs(day+2, False))
            else:
                # buy
                money = max(money, dfs(day+1, True) - prices[day])

            # skip
            money = max(money, dfs(day+1, holding))

            return money

        return dfs(0, False)