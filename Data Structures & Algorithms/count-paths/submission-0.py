class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        rows = m
        cols = n
        preRow = [1]*cols
        for r in range(rows-2, -1, -1):
            curRow = [1]*cols
            for c in range(cols-2, -1, -1):
                curRow[c] = preRow[c] + curRow[c+1]
            preRow = curRow
        return preRow[0]
        