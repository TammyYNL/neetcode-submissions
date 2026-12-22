class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [[0,1],[0,-1],[1,0],[-1,0]]
        num_row = len(board)
        num_col = len(board[0])
        word_len = len(word)
        used = set()

        def dfs(row, col, word_index):
            if word_index >= word_len:
                return True
            if row < 0 or row >= num_row or col < 0 or col >= num_col:
                return False
            if board[row][col] != word[word_index]:
                return False
            if (row, col) in used:
                return False
            used.add((row, col))
            for direction in directions:
                next_row = row + direction[0]
                next_col = col + direction[1]
                if dfs(next_row, next_col, word_index+1):
                    return True
            used.remove((row, col))
            return False
        
        for row in range(num_row):
            for col in range(num_col):
                if dfs(row, col, 0):
                    return True

        return False
        