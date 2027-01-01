from functools import lru_cache
class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        self.result = math.inf
        ROWS = len(grid)
        COLS = len(grid[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0), (-1, -1), (-1, 1), (1, 1), (1, -1)]
        visited = set()
        if grid[0][0]!=0:
            return -1
        else:
            queue = deque()
            queue.append((0, 0, 1))
            visited.add((0,0))
            while queue:
                r, c, cnt = queue.popleft()
                if r == ROWS-1 and c == COLS-1 and grid[r][c] == 0:
                    self.result=min(self.result, cnt)
                for r1, c1 in directions:
                    row = r+r1
                    col = c+c1
                    if row<0 or col<0 or row>=ROWS or col>=COLS or (row, col) in visited or grid[row][col]!=0:
                        continue
                    queue.append((row, col, cnt+1))
                    visited.add((row, col))
        return self.result if self.result!=math.inf else -1