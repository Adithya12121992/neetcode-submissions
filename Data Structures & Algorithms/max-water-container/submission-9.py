class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # this is a typical 2 pointer solution 
        # so basically we go from left and come from right as well to how much water each holds
        # and once we know that we compare the value to left and right index , and advance which ever is short

        max_water = 0
        i, j = 0, len(heights)-1
        while i<=j:
            # find , how much water it can hold ?
            distance = (j-i)
            max_water = max(max_water, distance*min(heights[i], heights[j]))

            if heights[i]<heights[j]:
                i+=1
            else:
                j-=1
        return max_water