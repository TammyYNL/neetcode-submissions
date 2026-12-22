class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        maxArea = 0

        def dfs(row:int, col:int) -> int:
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return 0

            if grid[row][col] == 0:
                return 0

            grid[row][col] = 0

            direction = [[1, 0], [-1, 0], [0, 1], [0, -1]]

            result = 0
            
            for d in direction:
                newRow = row + d[0]
                newCol = col + d[1]
                result += dfs(newRow, newCol)

            return result+1

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    maxArea = max(maxArea, dfs(r, c))
                
        return maxArea
                