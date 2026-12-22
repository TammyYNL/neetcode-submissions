class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = len(matrix)
        cols = len(matrix[0])

        zero_col_0 = False
        zero_row_0 = False

        for col in range(cols):
            if matrix[0][col] == 0:
                zero_row_0 = True

        for row in range(rows):
            if matrix[row][0] == 0:
                zero_col_0 = True

        for row in range(1, rows):
            for col in range(1, cols):
                if matrix[row][col] == 0:
                    matrix[0][col] = 0
                    matrix[row][0] = 0

        for row in range(1, rows):
            if matrix[row][0] == 0:
                for col in range(1, cols):
                    matrix[row][col] = 0

        for col in range(1, cols):
            if matrix[0][col] == 0:
                for row in range(1, rows):
                    matrix[row][col] = 0   

        if zero_row_0:
            for col in range(cols):
                matrix[0][col] = 0
        if zero_col_0:
            for row in range(rows):
                matrix[row][0] = 0     