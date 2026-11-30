class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        ROWS = len(board)
        COLS = len(board[0])
        indices_to_start = []
        seen = set()
        def dfs(r, c, i):
            seen.add((r, c))
            if i==len(word):
                return True
            for r1, c1 in directions:
                row = r+r1
                col = c+c1
                if row<0 or row>=ROWS or col<0 or col>=COLS or (row, col) in seen or board[row][col]!=word[i]:
                    continue
                
                if dfs(row, col, i+1):
                    return True
            seen.remove((r, c))
            return False


        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == word[0]:
                    # since the first index of the word is already macthing , send the send index 
                    if dfs(i, j, 1):
                        return True
        return False
