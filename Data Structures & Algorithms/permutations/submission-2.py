class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        used = [False]*len(nums)
        def dfs(interim_result):
            if len(interim_result) == len(nums):
                result.append(interim_result)
                return 
            for i in range(len(nums)):
                if used[i]:
                    continue
                used[i] = True
                interim_result.append(nums[i])
                dfs(interim_result.copy())
                interim_result.pop()
                used[i] = False
        dfs([])
        return result