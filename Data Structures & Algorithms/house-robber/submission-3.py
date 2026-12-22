class Solution:
    def rob(self, nums: List[int]) -> int:
        one, two, three = 0, 0, 0

        for num in nums:
            current = num + max(two, three)
            one, two, three = current, one, two

        return max(one, two, three)