class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS = len(board)
        COLS = len(board[0])
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        stack = []
        for i in [0, len(board)-1]:
            for j in range(len(board[i])):
                if board[i][j] == 'O':
                    stack.append((i, j))
        for i in range(1, len(board)-1):
            for j in [0, len(board[i])-1]:
                if board[i][j] == 'O':
                    stack.append((i, j))
                
        while stack:
            r, c = stack.pop()
            board[r][c] = 'T'

            for r1, c1 in directions:
                row = r+r1
                col = c+c1
                if row<0 or col<0 or row>=ROWS or col>=COLS or board[row][col]!='O':
                    continue
                stack.append((row, col))
        for r in range(len(board)):
            for c in range(len(board[r])):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'
        
