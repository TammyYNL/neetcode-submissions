class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        num_days = len(days)
        # remaining_days: cost_so_far
        dp = {1:costs[0], 7:costs[1], 30:costs[2]}

        for i in range(1, num_days):
            new_dp = {}
            
            for remaining_days, cost_so_far in dp.items():
                days_diff = days[i] - days[i-1]
                new_remaining = remaining_days - days_diff

                if new_remaining <= 0:
                    # buy 1 day ticket
                    new_dp[1] = min(new_dp.get(1, float("inf")), cost_so_far + costs[0])
                    # buy 7 day ticket
                    new_dp[7] = min(new_dp.get(7, float("inf")), cost_so_far + costs[1])
                    # buy 30 day ticket
                    new_dp[30] = min(new_dp.get(30, float("inf")), cost_so_far + costs[2])

                if new_remaining > 0:
                    new_dp[new_remaining] = min(new_dp.get(new_remaining, float("inf")), cost_so_far)

            dp = new_dp

        return min(dp.values())
