class Solution:
    def canJump(self, nums: List[int]) -> bool:
        count = len(nums)
        # start from last
        reachable = count-1
        for i in range(count-2, -1, -1):
            if reachable - i <= nums[i]:
                reachable = i
        return reachable == 0
                