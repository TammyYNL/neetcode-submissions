class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        numIslands = 0

        def discover(posX: int, posY:int) -> None:

            if posX < 0 or posX >= len(grid) or posY < 0 or posY >= len(grid[0]):
                return

            if grid[posX][posY] == "0":
                return
            
            grid[posX][posY] = "0"

            discover(posX+1, posY)
            discover(posX-1, posY)
            discover(posX, posY+1)
            discover(posX, posY-1)

        for row in range(0, len(grid)):
            for column in range(0, len(grid[0])):
                if grid[row][column] == "1":
                    numIslands += 1
                    discover(row, column)

        return numIslands