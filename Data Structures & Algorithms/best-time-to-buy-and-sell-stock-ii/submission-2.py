class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''dict1 = {}
        def dfs(i, buy=None):
            if i==len(prices):
                return 0
            # buy if buy == None , skip 
            # sell and calculate the profit if buy is not None , skip 
            interim_profit = 0
            if (i, buy) in dict1:
                return dict1[(i, buy)]
            if buy is None:
                buy_now_profit=dfs(i+1, buy=prices[i])
                skip_now_profit=dfs(i+1)
                dict1[(i, buy)] = max(buy_now_profit, skip_now_profit)
            else:
                with_sell_profit=(prices[i]-buy)
                with_sell_profit+=dfs(i+1)
                without_sell_profit=dfs(i+1, buy)
                dict1[(i, buy)] = max(with_sell_profit, without_sell_profit)
            return dict1[(i, buy)]
        return dfs(0, None)'''

        profit = 0
        prev = prices[0]
        for price in prices[1:]:
            if prev<price:
                profit+=(price-prev)
            prev = price
        return profit

