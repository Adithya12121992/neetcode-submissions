class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        cnt = math.inf
        min_rate, max_rate = 1, max(piles)

        def find_hrs(rate):
            res = 0
            for pile in piles:
                res+=math.ceil(pile/rate)
            return res

        while min_rate<=max_rate:
            rate = (min_rate + max_rate)//2
            hrs = find_hrs(rate)

            if hrs>h:
                # the rate is too slow
                min_rate = rate+1
            else:
                # rate is too fast , this works , but find a smaller value
                cnt = min(cnt, rate)
                max_rate = rate-1
        return cnt
