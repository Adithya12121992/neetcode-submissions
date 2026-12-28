class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        memo = {}
        def dfs(i, prev):
            if i == len(nums):
                return 0
            if (i, prev) in memo:
                return memo[(i, prev)]
            if prev == None:
                res = max(1+dfs(i+1, nums[i]), dfs(i+1, prev))
            else:
                if prev<nums[i]:
                    res = max(1+dfs(i+1, nums[i]), dfs(i+1, prev))
                else:
                    res = dfs(i+1, prev)
            memo[(i, prev)] = res
            return memo[(i, prev)]
        return dfs(0, None)
            