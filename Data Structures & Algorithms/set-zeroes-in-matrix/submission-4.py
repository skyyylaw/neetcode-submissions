class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        rows = len(matrix)
        cols = len(matrix[0])

        # for r in matrix: print(r)

        for r in range(rows):
            for c in range(cols):
                if matrix[r][c] == 0:
                    if type(matrix[r][0]) == int:
                        matrix[r][0] = [False, False]
                    if type(matrix[0][c]) == int:
                        matrix[0][c] = [False, False]
                    matrix[0][c][0] = True # go down
                    matrix[r][0][1] = True # go right
                    

        # for r in matrix: print(r)
        
        # populate downward
        for c in range(1, cols):
            if type(matrix[0][c]) == list and matrix[0][c][0]:
                for r in range(rows):
                    matrix[r][c] = 0
        
        # populate rightward
        for r in range(1, rows):
            if type(matrix[r][0]) == list and matrix[r][0][1]:
                for c in range(cols):
                    matrix[r][c] = 0
        
        if type(matrix[0][0]) == list:
            down, right = matrix[0][0]
            if down:
                for r in range(rows):
                    matrix[r][0] = 0
            if right:
                for c in range(cols):
                    matrix[0][c] = 0


        