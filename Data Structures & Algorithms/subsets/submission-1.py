class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = []

        def buildSubset(startIndex: int, subset: List[int]):
            results.append(subset)

            for i in range(startIndex, len(nums)):
                nextSubset = subset + [nums[i]]
                result = buildSubset(i+1, nextSubset)

            return results

        buildSubset(0, [])
        return results