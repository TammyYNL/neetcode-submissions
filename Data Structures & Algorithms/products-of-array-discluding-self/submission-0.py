class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix product
        prefixProduct = [1]*len(nums)
        prefixProduct[0] = nums[0]
        for i in range(1, len(nums), 1):
            prefixProduct[i] = prefixProduct[i-1]*nums[i]
        # suffix product
        suffixProduct = [1]*len(nums)
        suffixProduct[-1] = nums[-1]
        for j in range(len(nums)-2, -1, -1):
            suffixProduct[j] = suffixProduct[j+1]*nums[j]
        # result
        result = [1]*len(nums)
        result[0] = suffixProduct[1]
        result[-1] = prefixProduct[-2]
        for k in range(1, len(nums)-1, 1):
            result[k] = prefixProduct[k-1]*suffixProduct[k+1]
        return result
    