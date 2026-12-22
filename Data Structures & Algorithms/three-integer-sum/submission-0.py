class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        def twoSum(startIndex, target):
            hashset = set()
            result = set()
            for j in range(startIndex, len(nums), 1):
                num1 = nums[j]
                num2 = target - num1
                if num2 in hashset:
                    if num1 < num2:
                        result.add((num1, num2))
                    else:
                        result.add((num2, num1))
                hashset.add(num1)
            return result
        

        result = set()
        for i in range(len(nums)):
            num1 = nums[i]
            twoSumResult = twoSum(i+1, -num1)
            for num2, num3 in twoSumResult:
                if num1 < num2:
                    result.add((num1, num2, num3))
                elif num1 > num3:
                    result.add((num2, num3, num1))
                else:
                    result.add((num2, num1, num3))

        listResult = []
        for triplet in result:
            listResult.append(list(triplet))

        return listResult