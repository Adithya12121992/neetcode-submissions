class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dict1 = {}
        def dfs(r, c):
            if r==m-1 and c==n-1:
                return 1
            if (r,c) in dict1:
                return dict1[(r,c)]
            total = 0
            for r1, c1 in [(0, 1), (1, 0)]:
                row = r+r1
                col = c+c1
                if row>=m or col>=n or row<0 or col<0:
                    continue
                total+=dfs(row, col)
            dict1[(r,c)] = total
            return total
        return dfs(0,0)
