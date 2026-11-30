class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dict1 = {}
        def dfs(amount):
            if amount == 0:
                return 0
            elif amount <0:
                return 
            if amount in dict1:
                return dict1[amount]
            res = math.inf
            for coin in coins:
                if coin <= amount:
                    res = min(1+dfs(amount-coin), res)
            dict1[amount] = res
            return dict1[amount]
        res = dfs(amount)
        return res if res!=math.inf else -1