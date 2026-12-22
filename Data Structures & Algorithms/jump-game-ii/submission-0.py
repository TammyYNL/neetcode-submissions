class Solution:
    def jump(self, nums: List[int]) -> int:
        count = len(nums)

        far = [0 for _ in range(count)]
        for i in range(count):
            far[i] = i + nums[i]

        steps = 0
        floor = 0
        ceil = 0

        while ceil < count-1:
            ceil = max(far[floor:ceil+1])
            floor += 1
            steps += 1

        return steps