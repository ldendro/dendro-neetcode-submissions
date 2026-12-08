class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        tMatrix = [[0 for _ in range(len(matrix))] for _ in range(len(matrix[0]))]
        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                tMatrix[c][r]=matrix[r][c]
        return tMatrix