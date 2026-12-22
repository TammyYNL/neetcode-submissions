class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        rows = len(obstacleGrid)
        cols = len(obstacleGrid[0])

        if obstacleGrid[rows-1][cols-1] == 1:
            return 0

        prevRow = [0]*(cols+1)
        prevRow[cols-1] = 1

        # scan from bottom to up
        for r in range(rows-1, -1, -1):
            curRow = [0]*(cols+1)

            # scan right to left
            for c in range(cols-1, -1, -1):
                if obstacleGrid[r][c] == 0:
                    curRow[c] = curRow[c+1] + prevRow[c]

            prevRow = curRow
        
        return prevRow[0]

