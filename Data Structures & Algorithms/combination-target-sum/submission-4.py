class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def dfs(start, remaining, path):
            if remaining == 0:
                result.append(path.copy())
                return
            for i in range(start, len(nums)):
                num = nums[i]
                if num <=remaining:
                    path.append(num)
                    dfs(i, remaining-num, path)
                    path.pop()
        dfs(0, target, [])
        return result