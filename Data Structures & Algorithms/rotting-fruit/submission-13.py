class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        # since this is time out across all directions , it is a BFS problem
        min_cnt = math.inf
        fresh_fruit_cnt = 0
        queue = deque()

        for i in range(ROWS):
            for j in range(COLS):
                if grid[i][j] == 2:
                    # apend , (row, col, time=0)
                    queue.append((i, j, 0))
                if grid[i][j] == 1:
                    fresh_fruit_cnt+=1
        if fresh_fruit_cnt == 0:
            return 0
        while queue:
            r, c, t = queue.popleft()
            for r1, c1 in directions:
                row = r+r1
                col = c+c1
                if row<0 or col<0 or row>=ROWS or col>=COLS or grid[row][col]!=1:
                    continue
                grid[row][col] = 2
                fresh_fruit_cnt -= 1
                queue.append((row, col, t+1))
        if fresh_fruit_cnt !=0:
            return -1
        return t
        