class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        '''dict1 = set()
        for elem in nums:
            if elem in dict1:
                return True
            dict1.add(elem)
        return False'''
        nums.sort()
        for i in range(1, len(nums)):
            if nums[i-1] == nums[i]:
                return True
        return False
