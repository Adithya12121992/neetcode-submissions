class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_product = self.find_product(nums)
        right_product = self.find_product(nums, True)
        for i in range(len(left_product)):
            left_product[i]*=right_product[i]
        return left_product
    def find_product(self, list1, reverse=False):
        if reverse:
            list1 = list1[::-1]
        return_list = [1]*len(list1)
        for i in range(1, len(list1)):
            return_list[i] = return_list[i-1]*list1[i-1]
        if reverse:
            return return_list[::-1]
        return return_list
