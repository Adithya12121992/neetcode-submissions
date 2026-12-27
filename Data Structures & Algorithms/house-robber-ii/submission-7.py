class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}
        if len(nums) == 1:
            return nums[0]
        def dfs(i, used_first):
            if i >= len(nums):
                return 0
            if i==len(nums)-1 and used_first:
                return 0
            if (i,used_first) in memo:
                return memo[(i,used_first)]
            res =  max(dfs(i+1, used_first), nums[i]+dfs(i+2, used_first))
            memo[(i,used_first)] = res
            return res
        return max(dfs(1, False), nums[0]+dfs(2, True))