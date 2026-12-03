class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = set()
        for idx, elem in enumerate(nums):
            i, j =idx+1, len(nums)-1
            interim_sum = 0-(elem)
            while i<j:
                if nums[i]+nums[j] == interim_sum:
                    res.add((nums[idx], nums[i], nums[j]))
                    i+=1
                    j-=1
                elif nums[i]+nums[j] > interim_sum:
                    j-=1
                else:
                    i+=1
        return [list(x) for x in res]