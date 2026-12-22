class Solution:
    def checkValidString(self, s: str) -> bool:
        memo = {}

        def dfs(index, num_open) -> bool:
            if num_open < 0:
                return False

            if index == len(s):
                if num_open == 0:
                    return True
                return False
            
            key = (index, num_open)
            if key in memo:
                return memo[key]

            char = s[index]
            result = False
            if char == '(':
                result = dfs(index+1, num_open+1)
            if char == ')':
                result = dfs(index+1, num_open-1)
            if char == '*':
                result = (dfs(index+1, num_open+1) or dfs(index+1, num_open-1) or dfs(index+1, num_open))
            
            memo[key] = result
            return result
            
        return dfs(0, 0)