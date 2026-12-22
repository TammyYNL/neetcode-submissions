class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        rows = len(text1)
        cols = len(text2)

        preRow = [0]*(cols+1)

        for r in range(rows-1, -1, -1):
            curRow = [0]*(cols+1)
            for c in range(cols-1, -1, -1):
                if text1[r] == text2[c]:
                    curRow[c] = preRow[c+1] + 1
                else:
                    curRow[c] = max(preRow[c], curRow[c+1])
            preRow = curRow

        return preRow[0]