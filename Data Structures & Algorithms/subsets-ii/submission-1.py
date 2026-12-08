class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        set1 = set()
        def dfs(i, subset):
            if i == len(nums):
                set1.add(tuple(subset))
                return 
            subset.append(nums[i])
            dfs(i+1, subset.copy())
            subset.pop()
            dfs(i+1, subset.copy())
        dfs(0, [])
        return list(list(x) for x in set1)