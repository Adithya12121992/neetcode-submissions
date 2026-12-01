class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left , right = 0, len(nums)-1
        while left<=right:
            pivot = (left+right)//2
            if nums[pivot] == target:
                return pivot
            # check which side is sorted 
            elif nums[left]<=nums[pivot]:
                # left is sorted
                # always check for the sorted case scenario, else is reserved for the unsorted case
                if nums[left]<=target<nums[pivot]:
                    right = pivot-1
                else:
                    left = pivot+1
            else:
                # right is sorted
                # always check for the sorted case scenario, else is reserved for the unsorted case
                if nums[pivot]<target<=nums[right]:
                    left = pivot+1
                else:
                    right = pivot-1
        return -1