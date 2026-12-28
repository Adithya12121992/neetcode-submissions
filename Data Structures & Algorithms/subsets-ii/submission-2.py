class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = set()
        def dfs(i, subset):
            if i ==len(nums):
                result.add(tuple(subset))
                return
            # now we have 2 options 
            # 1 : add the elem at ith index and move to the next
            # 2 : ignore the element at ith index and move to next index
            subset.append(nums[i])
            dfs(i+1, subset.copy())
            subset.pop()
            dfs(i+1, subset.copy())
        nums.sort()
        dfs(0, [])
        return [list(x) for x in result]
            