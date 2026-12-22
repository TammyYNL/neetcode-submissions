class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        one, two = cost[len(cost)-1], 0

        for i in range(len(cost)-1, 0, -1):
            one, two = (cost[i-1] + min(one, two)) , one
        
        return min(one, two)