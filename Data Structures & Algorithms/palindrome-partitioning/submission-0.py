class Solution:
    def partition(self, s: str) -> List[List[str]]:
        n = len(s)

        def isPalindrome(start, end):
            while start < end:
                if s[start] != s[end]:
                    return False
                start += 1
                end -= 1
            return True

        def dfs(index):
            if index == n:
                return [[]]

            results = []

            for i in range(index, n):
                if isPalindrome(index, i):
                    dfsResults = dfs(i+1)
                    for dfsResult in dfsResults:
                        result = [s[index:i+1]] + dfsResult
                        results.append(result)
            
            return results

        return dfs(0)