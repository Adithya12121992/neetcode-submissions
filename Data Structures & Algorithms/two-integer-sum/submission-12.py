class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        memo = {}
        for i, elem in enumerate(nums):
            if target-elem in memo:
                return [memo[target-elem], i]
            else:
                memo[elem] = i
