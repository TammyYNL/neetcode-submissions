class Solution:
    def reverseBits(self, n: int) -> int:
        result = 0
        cur = n
        for _ in range(32):
            shifted = cur >> 1
            digit = cur - shifted * 2
            result = result * 2 + digit
            cur = shifted
        return result
