class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)-1

        while left < right:
            middle = (left + right) // 2

            # left is sorted
            if nums[middle] >= nums[left]:
                if nums[left] <= target <= nums[middle]:
                    right = middle
                else:
                    left = middle + 1

            # right is sorted
            else:
                if nums[middle] <= target <= nums[right]:
                    left = middle
                else:
                    right = middle - 1

        if nums[left] == target:
            return left
        return -1