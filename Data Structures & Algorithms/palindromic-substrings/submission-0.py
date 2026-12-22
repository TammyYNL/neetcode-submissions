class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        n = len(s)
        preRow = [False]*n

        for i in range(n-1, -1, -1):
            curRow = [False]*n
            for j in range(n):
                if i > j:
                    continue
                if i == j or (i == j-1 and s[i] == s[j]) or (s[i] == s[j] and preRow[j-1]):
                    curRow[j] = True
                    count += 1
            preRow = curRow
        
        return count
                        
                
