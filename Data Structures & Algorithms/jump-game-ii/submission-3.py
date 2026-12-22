class Solution:
    def jump(self, nums: List[int]) -> int:
        count = len(nums)

        steps = 0
        floor = 0
        ceil = 0

        while ceil < count-1:
            farthest = max(
                i + nums[i] for i in range(floor, ceil + 1)
            )
            floor = ceil + 1
            ceil = farthest
            steps += 1

        return steps