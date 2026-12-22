class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        result = 0
        n = len(nums)+1
        for num in nums:
            result = result ^ num
        for i in range(n):
            result = result ^ i
        return result        