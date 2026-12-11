class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        rowZeros = set()
        colZeros = set()
        for r in range(m):
            for c in range(n):
                if matrix[r][c] == 0:
                    rowZeros.add(r)
                    colZeros.add(c)
        
        for row in rowZeros:
            for i in range(n):
                matrix[row][i] = 0
        
        for col in colZeros:
            for j in range(m):
                matrix[j][col] = 0

         