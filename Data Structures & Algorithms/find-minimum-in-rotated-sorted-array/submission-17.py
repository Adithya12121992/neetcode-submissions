class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums)-1
        # here we check the picot with left and see whioch side of the array is sorted , left or the right 
        while left<=right:
            if left == right:
                break
            pivot = (left+right)//2
            if nums[pivot]>=nums[right]:
                # right is rotated, so the min is on the right
                left = pivot+1
            else:
                right = pivot
        return nums[left]