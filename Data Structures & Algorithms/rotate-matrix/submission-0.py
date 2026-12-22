class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        #Transpose
        for r in range(n):
            for c in range(r):
                temp = matrix[r][c]
                matrix[r][c] = matrix[c][r]
                matrix[c][r] = temp
        #Flip
        for c in range(n//2):
            for r in range(n):
                temp = matrix[r][c]
                matrix[r][c] = matrix[r][n-1-c]
                matrix[r][n-1-c] = temp