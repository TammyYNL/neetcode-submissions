class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        results = []

        def helper(numsSoFar: List[int], sumSoFar: int, startIndex: int) -> None:
            if sumSoFar > target:
                return
            if sumSoFar == target:
                results.append(numsSoFar)

            for i in range (startIndex, len(nums)):
                if (i == -1):
                    continue
                helper(numsSoFar + [nums[i]], sumSoFar + nums[i], i)

        helper([], 0, -1)
        return results