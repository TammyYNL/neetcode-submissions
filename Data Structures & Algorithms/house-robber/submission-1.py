class Solution:
    def rob(self, nums: List[int]) -> int:
        one, two, three = 0, 0, 0

        for i in range(len(nums)-1, -1, -1):
            nextValue = nums[i] + max(two, three)
            one, two, three = nextValue, one, two
        
        return max(one, two, three)