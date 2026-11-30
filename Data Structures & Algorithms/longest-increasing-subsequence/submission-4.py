class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dict1 = {}
        def dfs(i, prev):
            if i == len(nums):
                return 0
            if (i, prev) in dict1:
                return dict1[(i, prev)]
            if prev is None:
                res = max(1+dfs(i+1, nums[i]), dfs(i+1, prev))
            else:
                if prev<nums[i]:
                    res = max(1+dfs(i+1, nums[i]), dfs(i+1, prev))
                else:
                    res = dfs(i+1, prev)
            dict1[(i, prev)] = res
            return dict1[(i, prev)]
        return dfs(0, None)