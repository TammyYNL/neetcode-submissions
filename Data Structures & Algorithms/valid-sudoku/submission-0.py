class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # row
        for r in range(9):
            visited = set()
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in visited:
                    return False
                visited.add(board[r][c])
            
        # col
        for c in range(9):
            visited = set()
            for r in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in visited:
                    return False
                visited.add(board[r][c])

        # box
        for r in range(0, 9, 3):
            for c in range(0, 9, 3):
                visited = set()
                for dr in range(3):
                    for dc in range(3):
                        if board[r+dr][c+dc] == '.':
                            continue
                        if board[r+dr][c+dc] in visited:
                            return False
                        visited.add(board[r+dr][c+dc])

        return True