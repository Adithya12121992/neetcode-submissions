class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        used = [False]*len(nums)
        def dfs(path):
            if len(path) == len(nums):
                res.append(path)
            for i, num in enumerate(nums):
                if used[i]:
                    continue
                used[i] = True
                path.append(num)
                dfs(path.copy())
                path.pop()
                used[i] = False
        dfs([])
        return res