class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        left = 0
        right = num//2
        if num == 1:
            return True
        while left<=right:
            pivot = (left+right)//2
            if pivot**2 == num:
                return True
            elif pivot**2 > num:
                right = pivot-1
            else:
                left = pivot+1
        return False