class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        to_add = 1
        index = len(digits) -1
        result = [0] * (len(digits)+1)

        while index >=0:
            new_digit = int(digits[index]) + to_add
            if new_digit < 10:
                to_add = 0
                result[index+1] = new_digit
            else:
                result[index+1] == 0
            index -= 1

        if to_add:
            result[0] = 1
            return result
        else:
            return result[1:]