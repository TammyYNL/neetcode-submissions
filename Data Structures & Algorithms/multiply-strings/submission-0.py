class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        total = 0
        len_1 = len(num1)
        len_2 = len(num2)

        factor_2 = 1
        for i in range(len_2-1, -1, -1):
            digit_2 = int(num2[i])

            factor_1 = 1
            for j in range(len_1-1, -1,-1):
                digit_1 = int(num1[j])
                total += digit_2 * digit_1 * factor_2 * factor_1
                factor_1 *= 10

            factor_2 *= 10

        return str(total)