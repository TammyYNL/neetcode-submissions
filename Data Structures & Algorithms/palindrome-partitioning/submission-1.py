class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # check all possible substring and store the isPalindrome result in 2d array
        # DFS + backtracking to find all possible combination

        n = len(s)
        dp = [[False]*n for _ in range(n)]
        
        for i in range(n-1, -1, -1):
            for j in range(n):
                if i > j:
                    continue
                if i == j:
                    dp[i][j] = True
                    continue
                if i == j-1 and s[i] == s[j]:
                    dp[i][j] = True
                    continue
                dp[i][j] = (s[i] == s[j] and dp[i+1][j-1])
        
        results = []
        def dfs(path, index):
            if index == n:
                results.append(path.copy())
            for i in range(index, n):
                if dp[index][i]:
                    path.append(s[index:i+1])
                    dfs(path, i+1)
                    path.pop()

        dfs([], 0)
        return results