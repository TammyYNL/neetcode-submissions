class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        travel_days = set(days)
        last_day = days[-1]

        # dp[d]: minimum cost to cover travel through day d
        dp = [0] * (last_day + 1)

        for d in range(1, last_day + 1):
            if d not in travel_days:
                dp[d] = dp[d - 1]
            else:
                dp[d] = min(
                    dp[d - 1] + costs[0],
                    dp[max(0, d - 7)] + costs[1],
                    dp[max(0, d - 30)] + costs[2]
                )

        return dp[last_day]