class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1

        while l<r:
            pivot = (l+r)//2

            # now we have 2 cases
            # if the nums[pivot]> nums[r] --> there is a rotation in the right of the pivot, so the minimum is on the right 
            # else: there is no rotation to the right and the min(nums) is on the left of the pivot

            if nums[pivot]>=nums[r]:
                # rotation is on the right and min is on the right 
                l = pivot+1
            else:
                r = pivot
        return nums[l]
