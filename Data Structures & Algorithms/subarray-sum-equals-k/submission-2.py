class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        result = 0
        curr_sum = 0
        dict1 = {0:1}
        for elem in nums:
            curr_sum += elem
            diff = curr_sum-k
            result+=dict1.get(diff, 0)
            dict1[curr_sum] = 1+dict1.get(curr_sum, 0)
        return result