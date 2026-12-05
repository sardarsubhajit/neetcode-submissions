class Solution:
    @staticmethod
    def isValidRow(board):
        visited = {}
        for row in board:
            visited.clear()
            for item in row:
                if item == '.':
                    continue
                if not visited.get(item):
                    visited[item] = 1
                else:
                    return False
        return True

    @staticmethod
    def isValidCol(board):
        visited = {}
        for i in range(len(board)):
            visited.clear()
            for j in range(len(board[i])):
                item  = board[j][i]
                if item == '.':
                    continue
                if not visited.get(item):
                    visited[item] = 1
                else:
                    return False
        return True

    @staticmethod
    def isValidGrid(board):
        visited = {}
        x1, y1, x2, y2 = 0, 0, 2, 2
        while x1 < 9:
            visited.clear()
            for i in range(x1, x2+1):
                for j in range(y1, y2+1):
                    item  = board[i][j]
                    if item == '.':
                        continue
                    if not visited.get(item):
                        visited[item] = 1
                    else:
                        return False
            if y1 < 6 and y2 < 8:
                y1 += 3
                y2 += 3
            else:
                x1, y1, x2, y2 = x1+3, 0, x2+3, 2
        
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        if not board:
            return False

        if not Solution.isValidRow(board):
            return False
        if not Solution.isValidCol(board):
            return False
        if not Solution.isValidGrid(board):
            return False
        return True
        