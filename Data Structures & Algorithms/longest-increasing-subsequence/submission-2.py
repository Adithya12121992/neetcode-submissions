class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dict1 = {}
        def dfs(i, prev):
            if i == len(nums):
                return 0
            key = (i, prev)
            if key in dict1:
                return dict1[key]
            if prev is None:
                res = max(dfs(i+1, prev), 1+dfs(i+1, nums[i]))
            else:
                if nums[i]>prev:
                    res = max(dfs(i+1, prev), 1+dfs(i+1, nums[i]))
                else:
                    res = dfs(i+1, prev)
            dict1[key] = res
            return res
        

        return dfs(0, None)