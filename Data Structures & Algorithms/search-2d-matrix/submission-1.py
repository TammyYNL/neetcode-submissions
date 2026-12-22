class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # flattern the 2D matrix
        num_rows = len(matrix)
        num_cols = len(matrix[0])

        l = 0
        r = num_rows * num_cols -1

        while l <= r:
            index = (l+r) // 2
            row = index // num_cols
            col = index % num_cols
            candidate = matrix[row][col]
            if candidate == target:
                return True
            elif candidate < target:
                l = index + 1
            else:
                r = index -1

        return False 
