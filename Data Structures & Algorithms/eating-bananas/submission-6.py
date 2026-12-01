class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        min_rate = math.inf
        left = 1
        right = max(piles)

        def find_rate(rate):
            res = 0
            for each_pile in piles:
                res+=math.ceil(each_pile/rate)
            return res

        while left<=right:
            rate = (left+right)//2
            hrs = find_rate(rate)
            if hrs>h:
                # rate too slow , increase the rate 
                left = rate+1
            else:
                # rate is feasible , cehck for slower rate
                right = rate-1
                min_rate = min(min_rate, rate)
        return min_rate