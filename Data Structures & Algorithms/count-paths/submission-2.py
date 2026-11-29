class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        directions = [(0,1), (1,0)]
        ROWS = m
        COLS = n
        dict1={}
        def dfs(r, c):
            # exit criteria
            if r == ROWS-1 and c == COLS-1:
                return 1
            if (r,c) in dict1:
                return dict1[(r,c)]
            total = 0
            for r1, c1 in directions:
                row = r+r1
                col = c+c1
                if row>=ROWS or col>=COLS or row<0 or col<0:
                    continue
                total+=dfs(row, col)
            dict1[(r,c)] = total
            return dict1[(r,c)]
        return dfs(0,0)
