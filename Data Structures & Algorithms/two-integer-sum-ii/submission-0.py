class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        index1 = 0
        index2 = len(numbers)-1

        while index1 < index2:
            cur_sum = numbers[index1] + numbers[index2]
            if cur_sum == target:
                return [index1+1, index2+1]
            if cur_sum > target:
                index2 -= 1
            else:
                index1 += 1
