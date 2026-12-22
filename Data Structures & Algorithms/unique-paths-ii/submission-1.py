class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])

        if obstacleGrid[rows-1][cols-1] == 1:
            return 0

        prevRow = [0]*cols
        prevRow[cols-1] = 1

        # init bottom row
        for c in range(cols-2, -1, -1):
            if obstacleGrid[rows-1][c] == 1:
                prevRow[c] = 0
            else:
                prevRow[c] = prevRow[c+1]

        # scan from bottom to up
        for r in range(rows-2, -1, -1):
            curRow = [0]*cols

            # init right most column
            if obstacleGrid[r][cols-1] == 1:
                curRow[cols-1] = 0
            else:
                curRow[cols-1] = prevRow[cols-1]

            # scan right to left
            for c in range(cols-2, -1, -1):
                if obstacleGrid[r][c] == 1:
                    curRow[c] = 0
                else:
                    curRow[c] = curRow[c+1] + prevRow[c]

            prevRow = curRow
        
        return prevRow[0]

