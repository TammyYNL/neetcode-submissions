from functools import cache

class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        n = len(nums)
        numsWithPadding = [1]*(n+2)
        numsWithPadding[1:n+1] = nums

        @cache
        def dfs(left, right):
            if right < left:
                return 0

            maxCoins = 0
            
            for i in range(left, right+1):
                lastBrust = numsWithPadding[i] * numsWithPadding[left-1] * numsWithPadding[right+1]
                total = lastBrust + dfs(left, i-1) + dfs(i+1, right)
                maxCoins = max(total, maxCoins)

            return maxCoins
              
        return dfs(1,n)


