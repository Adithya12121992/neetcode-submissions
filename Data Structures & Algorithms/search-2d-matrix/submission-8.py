class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        # find the row number first 
        def find_row_number():
            left = 0
            right = len(matrix)-1
            while left<=right:
                pivot = (left+right)//2
                if matrix[pivot][0]<= target <= matrix[pivot][-1]:
                    return pivot
                elif matrix[pivot][0] < target:
                    left = pivot+1
                else:
                    right = pivot-1
        row = find_row_number()
        if row is None:
            return False
        left = 0
        right = len(matrix[row])-1
        list1 = matrix[row]
        while left<=right:
            pivot = (left+right)//2
            if list1[pivot] == target:
                return True
            elif list1[pivot]< target:
                left = pivot+1
            else:
                right = pivot-1
        return False
