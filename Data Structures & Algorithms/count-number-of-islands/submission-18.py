class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [(0, 1), (1, 0), (-1, 0), (0, -1)]
        islands = 0
        seen = set()
        '''def dfs(r, c):
            #grid[r][c] = '0'
            seen.add((r,c))
            for r1, c1 in directions:
                row = r+r1
                col = c+c1
                if row<0 or col<0 or row>=ROWS or col>=COLS or grid[row][col]!='1' or (row, col) in seen:
                    continue
                dfs(row, col)'''
        queue = deque()
        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == '1' and (i, j) not in seen:
                    '''dfs(i, j)'''
                    queue.append((i, j))
                    seen.add((i, j))
                    while queue:
                        r, c = queue.popleft()
                        for r1, c1 in directions:
                            row = r+r1
                            col = c+c1
                            if row<0 or col<0 or row>=ROWS or col>=COLS or grid[row][col]!='1' or (row, col) in seen:
                                continue
                            queue.append((row, col))
                            seen.add((row,col))
                    islands+=1
        return islands