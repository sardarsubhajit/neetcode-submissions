class Solution:
    @staticmethod
    def isValidRow(board):        
        for row in board:
            visited = set()
            for item in row:
                if item.isdigit() and item in visited:
                    return False
                elif item.isdigit():
                    visited.add(item)
        return True
    
    @staticmethod
    def isValidCol(board):        
        for i in range(len(board)):
            visited = set()
            for j in range(len(board[i])):
                if board[j][i].isdigit() and board[j][i] in visited:
                    return False
                elif board[j][i].isdigit():
                    visited.add(board[j][i])
        return True

    @staticmethod
    def isValidGrid(board):
        r1, c1, r2, c2 = 0,0,2,2
        while r1 < len(board):
            grid = [row[c1:c2+1] for row in board[r1:r2+1]]
            
            visited = set()
            for row in grid:                
                for item in row:
                    if item != '.' and item in visited:
                        return False
                    elif item.isdigit():
                        visited.add(item)
            
            if c2 < len(board[r2])-1:
                c1, c2 = c1+3, c2+3
            else:
                r1, c1, r2, c2 = r1+3, 0, r2+3, 2
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if not board:
            return True
        
        return (
            Solution.isValidRow(board)
            and Solution.isValidCol(board)
            and Solution.isValidGrid(board)
        )