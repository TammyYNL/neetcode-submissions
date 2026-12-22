class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        INF = 2147483647
        rows = len(grid)
        cols = len(grid[0])
        direction = [[1,0],[-1,0],[0,1],[0,-1]]
        distance = 0

        queue = deque()

        # find treasure
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r,c))

        # bfs
        # stop when hit edges, -1, 0, or a marked island 
        while queue:
            curLen = len(queue)
            distance += 1

            for i in range(curLen):
                curRow, curCol = queue.popleft()

                for d in direction:
                    newRow, newCol = curRow + d[0], curCol + d[1]

                    if newRow < 0 or newCol < 0 or newRow >= rows or newCol >= cols:
                        continue
                    
                    if grid[newRow][newCol] != INF:
                        continue
                    
                    queue.append((newRow, newCol))
                    grid[newRow][newCol] = distance