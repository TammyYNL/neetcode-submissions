class Solution:
    def isValid(self, s: str) -> bool:
        mapping = {'{':'}', '[':']', '(':')'}
        stack = []
        for char in s:
            if char in mapping:
                stack.append(char)
            else:
                if len(stack) == 0 or mapping[stack.pop()] != char:
                    return False
        return len(stack) == 0