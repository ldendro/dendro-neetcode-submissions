class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m, n = len(matrix), len(matrix[0])
        res = []
        def spiral(rows, cols, r, c, dr, dc):
            if rows == 0 or cols == 0:
                return res
            for i in range(cols):
                r += dr
                c += dc
                res.append(matrix[r][c])
            
            return spiral(cols, rows-1, r, c, dc, -dr)

        return spiral(m, n, 0, -1, 0, 1)