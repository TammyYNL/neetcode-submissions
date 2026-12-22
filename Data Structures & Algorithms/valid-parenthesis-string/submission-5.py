class Solution:
    def checkValidString(self, s: str) -> bool:
        min_open = 0
        max_open = 0

        for i in range(len(s)-1, -1, -1):
            if s[i] == '(':
                min_open = max(0, min_open - 1)
                max_open = max_open - 1
                if max_open < 0:
                    return False
            elif s[i] == ')':
                min_open += 1
                max_open += 1
            else:
                min_open = max(0, min_open - 1)
                max_open += 1

        return min_open == 0