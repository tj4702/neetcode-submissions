class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        # validate the rows and columns first and then the boxes each 

        for row in range(9):
            curr_row = [int(s) for s in board[row] if s.isdigit()]
            if len(set(curr_row)) != len(curr_row):
                # print('Row is incorrect')
                return False
        
        for c in range(9):
            curr_col = []
            for r in range(9):
                if board[r][c].isdigit():
                    curr_col.append(int(board[r][c]))
            
            if len(set(curr_col)) != len(curr_col):
                # print('col is incorrect')
                return False
        
        for square in range(9):
            grid = []
            for i in range(3):
                for j in range(3):
                    row = (square//3) * 3 + i 
                    col = (square %3) * 3 + j 

                    if board[row][col].isdigit():
                        grid.append(int(board[row][col]))
                
            if len(set(grid)) != len(grid):
                # print('grid is incorrect')
                return False
        
        return True










