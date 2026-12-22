class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = sum(nums)
        
        s1_sum = {0}

        for num in nums:
            new_s1_sum = set()
            for value in s1_sum:
                new_s1_sum.add(value)
                new_s1_sum.add(value + num)
            s1_sum = new_s1_sum

        for value in s1_sum:
            if value == total_sum - value:
                return True

        return False