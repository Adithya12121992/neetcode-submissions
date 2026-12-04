class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)-1
        while left<=right:
            pivot = (left+right)//2
            # if pivot == target return pivot
            if nums[pivot] == target:
                return pivot
            elif nums[left]<=nums[pivot]:
                # left might be rotated
                if nums[left]<=target<nums[pivot]:
                    right = pivot
                else:
                    left = pivot+1
            else:
                # the right is rotated
                if nums[pivot]<target<=nums[right]:
                    left = pivot+1
                else:
                    right = pivot
        return -1


            