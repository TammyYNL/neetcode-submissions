class Solution:
    def countBits(self, n: int) -> List[int]:
        result = [0] * (n+1)
        for i in range(n+1):
            number = i
            count = 0
            while number > 0:
                if number & 1 == 1:
                    count += 1
                number = number >> 1
            result[i] = count
        return result