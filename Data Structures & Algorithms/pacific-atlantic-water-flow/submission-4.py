class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # find pacific set first 
        ROWS = len(heights)-1
        COLS = len(heights[0])-1
        atlantic = set()
        pacific = set()
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]
        def dfs(r, c, visit, prevHeight):
            if (r, c) in visit or r<0 or r>ROWS or c<0 or c>COLS or heights[r][c]<prevHeight:
                return 
            visit.add((r,c))
            for r1, c1 in directions:
                dfs(r1+r, c1+c, visit, heights[r][c])
            
        for i in range(len(heights[0])):
            dfs(0,i, pacific, heights[0][i])
        for i in range(len(heights)):
            dfs(i,0, pacific, heights[i][0])

        for i in range(len(heights)):
            dfs(i, len(heights[i])-1, atlantic, heights[i][-1])
        for i in range(len(heights[-1])):
            dfs(len(heights)-1, i, atlantic, heights[-1][i])

        return ([list(x) for x in (pacific & atlantic)])
