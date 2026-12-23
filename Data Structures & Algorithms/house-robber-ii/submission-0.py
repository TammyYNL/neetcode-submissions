class Solution:
    def rob(self, nums: List[int]) -> int:
        # sentinal
        dp = [0,0,0]
        n = len(nums)

        total = nums[0]

        # exclude last house
        for i in range(0, n-1):
            money = nums[i] + max(dp[0], dp[1])
            total = max(total, money)
            dp = [dp[1], dp[2], money]

        dp = [0, 0, 0]

        # exclude first house
        for i in range(1, n):
            money = nums[i] + max(dp[0], dp[1])
            total = max(total, money)
            dp = [dp[1], dp[2], money]

        return total