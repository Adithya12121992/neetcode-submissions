class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left = 0
        right = len(nums)-1
        result = [-1, -1]
        while left<=right:
            pivot = (left+right)//2
            if nums[pivot] < target:
                left = pivot+1
            elif nums[pivot] > target:
                right = pivot-1
            elif nums[pivot] == target:
                # we have to find min and max , as we just found 1 of the elem 
                # so we have to branch out for both directions , left to find min and right to find max 
                # finding left most, since the min index could be to the left .
                left1 = left
                right1 = pivot
                while left1<=right1:
                    pivot1 = (left1+right1)//2
                    if nums[pivot1] < target:
                        left1 = pivot1+1
                    else:
                        right1 = pivot1-1
                result[0] = left1
                left1 = pivot
                right1 = right
                while left1<=right1:
                    pivot1 = (left1+right1)//2
                    if nums[pivot1] <= target:
                        left1 = pivot1+1
                    else:
                        right1 = pivot1-1
                result[1] = right1
                return result
        return result

