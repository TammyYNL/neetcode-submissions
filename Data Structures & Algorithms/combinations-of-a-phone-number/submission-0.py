class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        n = len(digits)
        results = []
        path = []
        # map, digit -> chars
        digitMap = {
            "2": "abc", 
            "3": "def", 
            "4": "ghi", 
            "5": "jkl", 
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        # dfs
        def dfs(index):
            if index == n:
                results.append("".join(path))
                return
            digit = digits[index]
            chars = digitMap[digit]
            for char in chars:
                path.append(char)
                dfs(index+1)
                path.pop()

        if n == 0:
            return []

        dfs(0)
        return results