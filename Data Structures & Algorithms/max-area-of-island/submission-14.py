class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        res = 0
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        visited = set()
        def dfs(r, c, interim_cnt=0):
            visited.add((r,c))
            interim_cnt+=1
            for r1, c1 in directions:
                row = r1+r
                col = c1+c
                if row <0 or col<0 or row>=ROWS or col>=COLS or grid[row][col] != 1 or (row, col) in visited:
                    continue
                interim_cnt = dfs(row, col, interim_cnt)
            return interim_cnt
        for i in range(len(grid)):
            for j in range(len(grid[i])):
                if grid[i][j] == 1 and (i, j) not in visited:
                    res = max(res, dfs(i, j, 0))
        return res
