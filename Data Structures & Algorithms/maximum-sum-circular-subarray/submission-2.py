class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # maxSubarray
        maxSum = float('-inf')
        curSum = 0

        for num in nums:
            curSum = max(0, curSum)
            curSum += num
            maxSum = max(maxSum, curSum)

        # minSubarray
        minSum = float('inf')
        curSum = 0
        totalSum = 0

        for num in nums:
            curSum = min(0, curSum)
            curSum += num
            minSum = min(minSum, curSum)
            totalSum += num

        if totalSum == minSum:
            return maxSum

        return max(maxSum, totalSum - minSum)