class Solution:
    def solve(self, board: List[List[str]]) -> None:
        # from edge "O", mark connected to edge
        rows = len(board)
        cols = len(board[0])
        connectedToEdges = [[False]*cols for _ in range(rows)]
        directions = [[1,0],[-1,0],[0,1],[0,-1]]

        # dfs 
        def dfs(row, col):
            if row < 0 or row >= rows or col < 0 or col >= cols:
                return
            
            if board[row][col] == "X":
                return

            if connectedToEdges[row][col]:
                return

            connectedToEdges[row][col] = True

            for dr, dc in directions:
                new_row = row + dr
                new_col = col + dc
                dfs(new_row, new_col)

        for c in range(cols):
            dfs(0, c)
            dfs(rows-1, c)
        for r in range(1, rows-1):
            dfs(r,0)
            dfs(r, cols-1)

        # scan board, change O to X if not connected to edge
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    if connectedToEdges[r][c] == False:
                        board[r][c] = "X"

