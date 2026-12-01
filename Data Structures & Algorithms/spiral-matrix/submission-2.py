class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        rows = len(matrix)
        cols = len(matrix[0])
        
        delta = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        d = 0

        r, c = 0, 0
        output = []
        
        while len(output) != rows * cols:
            output.append(matrix[r][c])
            matrix[r][c] = None

            nextR, nextC = r + delta[d][0], c + delta[d][1]
            if nextR < 0 or nextR >= rows or nextC < 0 or nextC >= cols or matrix[nextR][nextC] == None:
                d = (d + 1) % 4
                nextR, nextC = r + delta[d][0], c + delta[d][1]
            
            r, c = nextR, nextC
        
        return output
        