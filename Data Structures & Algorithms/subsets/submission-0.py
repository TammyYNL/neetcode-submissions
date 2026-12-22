class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        def buildSubset(startIndex: int, subset: List[int]) -> List[List[int]]:
            if startIndex == len(nums):
                return None

            results = []
            nextSubset = subset + [nums[startIndex]]
            results.append(nextSubset)

            for i in range(startIndex, len(nums)):
                result = buildSubset(i+1, nextSubset)
                if (result):
                    results.extend(result)

            return results
            
        results = [[]]
        for i in range(len(nums)):
            results.extend(buildSubset(i, []))
        return results