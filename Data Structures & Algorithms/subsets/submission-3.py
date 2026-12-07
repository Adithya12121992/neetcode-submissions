class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        all_subsets = []
        def dfs(i, subset):
            if i == len(nums):
                all_subsets.append(subset)
                return
            subset.append(nums[i])
            dfs(i+1, subset.copy())
            subset.pop()
            dfs(i+1, subset.copy())
        dfs(0, [])
        return all_subsets