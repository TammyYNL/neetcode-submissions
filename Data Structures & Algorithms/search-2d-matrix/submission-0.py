class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        num_row = len(matrix)
        num_col = len(matrix[0])

        # find the row
        row_l = 0
        row_r = num_row-1
        while row_l < row_r:
            row = (row_l + row_r) // 2
            row_end = matrix[row][num_col-1]
            if row_end == target:
                return True
            elif row_end < target:
                row_l = row + 1
            else:
                row_r = row

        if row_l > row_r:
            return False

        # row_l == row_r

        # find the col
        col_l = 0
        col_r = num_col-1
        while col_l <= col_r:
            col = (col_l + col_r) // 2
            candidate = matrix[row_l][col]
            if candidate == target:
                return True
            elif candidate < target:
                col_l = col + 1
            else:
                col_r = col - 1

        return False




