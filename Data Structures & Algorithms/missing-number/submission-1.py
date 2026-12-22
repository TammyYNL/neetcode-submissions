class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)+1
        sum_n = 0
        sum_nums = 0
        for num in nums:
            sum_nums += num
        for i in range(n):
            sum_n += i
        return sum_n - sum_nums