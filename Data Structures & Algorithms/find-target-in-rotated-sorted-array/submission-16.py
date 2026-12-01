class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0,len(nums)-1
        while left<=right:
            pivot = (left+right)//2
            
            # 3 cases 
            # 1. if the target is in pivot
            if nums[pivot] == target:
                return pivot
            # 2. if the target is in right array, handle both rotated and unrotated condition
            # check for the value if it falls between pivot and right
            elif nums[left]<=nums[pivot]:
                if nums[left]<=target<nums[pivot]:
                    right = pivot
                else:
                    left = pivot+1
            # 3. if the target is in left subarray, handle both rotated and unrotated condition
            else:
                if nums[pivot]<target<=nums[right]:
                    left = pivot+1
                else:
                    right = pivot
        return -1

            