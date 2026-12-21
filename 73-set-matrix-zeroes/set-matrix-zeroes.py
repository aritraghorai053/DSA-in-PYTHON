class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])

        row = [0] * m
        col = [0] * n

        for i in range(0, m):
            for j in range(0, n):
                if matrix[i][j] == 0:
                    row[i] = 1
                    col[j] = 1

        for i in range(0, m):
            for j in range(0, n):
                if row[i] == 1 or col[j] == 1:
                    matrix[i][j] = 0