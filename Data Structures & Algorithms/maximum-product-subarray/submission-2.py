class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        curMax = nums[0]
        curMin = nums[0]
        maxProduct = curMax

        for i in range(1, len(nums), 1):
            nextMax = max(max(curMax * nums[i], curMin * nums[i]), nums[i])
            nextMin = min(min(curMax * nums[i], curMin * nums[i]), nums[i])
            maxProduct = max(maxProduct, nextMax)
            curMax = nextMax
            curMin = nextMin
        
        return maxProduct
        
