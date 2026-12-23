class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return nums[0]

        def rob_linear(start: int, end: int) -> int:
            prev3 = prev2 = prev1 = 0

            for i in range(start, end):
                curr = nums[i] + max(prev3, prev2)
                prev3, prev2, prev1 = prev2, prev1, curr

            return max(prev1, prev2)

        return max(
            rob_linear(0, n - 1),  # Exclude the last house
            rob_linear(1, n)       # Exclude the first house
        )