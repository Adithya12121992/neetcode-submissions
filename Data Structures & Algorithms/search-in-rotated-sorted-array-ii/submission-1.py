class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        left , right = 0, len(nums)-1
        while left<=right:
            pivot = (left+right)//2
            if nums[pivot] == target:
                return True
            if nums[pivot] == nums[left] == nums[right]:
                left+=1
                right-=1
            elif nums[pivot]>nums[right]:
                # right is unsorted , cehck for the valid case in left
                if nums[left]<=target<nums[pivot]:
                    right = pivot-1
                else:
                    left = pivot+1
            else:
                if nums[pivot]<target<=nums[right]:
                    left = pivot+1
                else:
                    right = pivot-1
        return False