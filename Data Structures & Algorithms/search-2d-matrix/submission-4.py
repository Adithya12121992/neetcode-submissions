class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # find the row first 
        def find_row_number():
            left, right = 0, len(matrix)-1
            while left<=right:
                pivot = (left+right)//2
                if matrix[pivot][0]<= target <= matrix[pivot][-1]:
                    return pivot
                elif matrix[pivot][0]>target:
                    right = pivot-1
                else:
                    left= pivot+1
        row_number = find_row_number()
        if row_number is None:
            return False
        # now do a bin search on the same row 
        row = matrix[row_number]
        left, right = 0, len(row)-1
        while left<=right:
            pivot = (left+right)//2
            if row[pivot] == target:
                return True
            elif target < row[pivot]:
                right = pivot-1
            else:
                left = pivot+1
        return False