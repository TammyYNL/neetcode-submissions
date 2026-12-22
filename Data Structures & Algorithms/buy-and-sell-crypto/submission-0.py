class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l, r = 0, 0
        profit = 0
        for index, price in enumerate(prices):
            if price <= prices[l]:
                l = index
            else:
                profit = max (profit, price - prices[l])
        return profit