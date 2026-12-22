class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        # sum -> num of ways
        dp = {0:1}

        for num in nums:
            next_dp = {}
            for total,ways in dp.items():
                next_dp[total + num] = next_dp.get(total + num, 0) + ways
                next_dp[total - num] = next_dp.get(total - num, 0) + ways
            dp = next_dp
        
        return dp.get(target, 0)