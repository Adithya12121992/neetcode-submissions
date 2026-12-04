class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)-1
        while left<=right:
            pivot = (left+right)//2
            # if pivot == target return pivot
            if nums[pivot] == target:
                return pivot
            elif nums[pivot]>nums[right]:
                # the right is rotated, so first check if the target is present in the left
                if nums[left]<=target<nums[pivot]:
                    right = pivot -1
                else:
                    left = pivot + 1
            else:
                # the left is rotated , now check if the target is present in right 
                if nums[pivot]<target<=nums[right]:
                    left = pivot+1
                else:
                    right = pivot-1
        return -1


