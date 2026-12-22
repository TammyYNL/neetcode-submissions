class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = sum(nums)

        if total_sum % 2 != 0:
            return False

        target = total_sum // 2
        
        s1_sum = {0}

        for num in nums:
            new_s1_sum = s1_sum.copy()

            for value in s1_sum:
                new_sum = value + num
                if new_sum == target:
                    return True
                if new_sum < target:
                    new_s1_sum.add(new_sum)

            s1_sum = new_s1_sum

        return False