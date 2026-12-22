class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        rows = len(word1)
        cols = len(word2)
        # sentinel padding
        pre_row = [cols-i for i in range(cols+1)]
        # bottom to top
        for r in range(rows-1, -1, -1):
            cur_row = [0] * (cols+1)
            cur_row[cols] = rows - r
            # right to left
            for c in range(cols-1, -1, -1):
                if word1[r] == word2[c]:
                    cur_row[c] = pre_row[c+1]
                else:
                    cur_row[c] = 1 + min(pre_row[c], pre_row[c+1], cur_row[c+1])
            pre_row = cur_row

        return pre_row[0]
