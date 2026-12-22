class Solution:
    def checkValidString(self, s: str) -> bool:
        memo = {}

        def dfs(index, num_open) -> bool:
            if num_open < 0:
                return False

            if index == len(s):
                return num_open == 0
            
            key = (index, num_open)
            if key in memo:
                return memo[key]

            char = s[index]
            if char == '(':
                result = dfs(index+1, num_open+1)
            elif char == ')':
                result = dfs(index+1, num_open-1)
            else:
                result = (dfs(index+1, num_open+1) 
                    or dfs(index+1, num_open-1) 
                    or dfs(index+1, num_open))
            
            memo[key] = result
            return result

        return dfs(0, 0)