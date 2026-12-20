class Solution:
    def isValidSudoku(self, matrix: list[list[str]]) -> bool:
        
            rows = matrix.copy()
            cols = [[0]*len(matrix[0]) for i in range(len(matrix))]
            for i in range(len(matrix)):
                for j in range(len(matrix[0])):
                 cols[i][j] = matrix[j][i]


            # coloums checking
            for i in range(len(matrix)):
                seen_c = set()
                for j in range(len(matrix[0])):
                    if cols[i][j] != ".":
                        if cols[i][j] in seen_c:
                            return(False)
                            break
                        seen_c.add(cols[i][j])

            # Row check

            for i in range(len(matrix)):
                seen_r = set()
                for j in range(len(matrix[0])):
                    if rows[i][j] != ".":
                        if rows[i][j] in seen_r:
                            return(False)
                            break
                        seen_r.add(rows[i][j])

            for box_row in range(0, 9, 3):
                for box_col in range(0, 9, 3):

                    seen = set()

                    for i in range(box_row, box_row + 3):
                        for j in range(box_col, box_col + 3):

                            num = matrix[i][j]

                            if num == ".":
                                continue

                            if num in seen:
                                return(False)
                                break
                            
                            seen.add(num)

            return(True)


                    
                    