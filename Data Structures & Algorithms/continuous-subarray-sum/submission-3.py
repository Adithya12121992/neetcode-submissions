class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        dict1 = {0:-1}
        res = 0
        for r in range(len(nums)):
            res+=nums[r]
            rem = res%k
            if rem in dict1:
                if r-dict1[rem]>=2:
                    return True
            else:
                dict1[rem] = r
        return False