class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dict1 = {}
        def dfs(amount):
            res = math.inf
            if amount == 0:
                return 0
            if amount in dict1:
                return dict1[amount]
            for coin in coins:
                if coin<=amount:
                    res = min(1+dfs(amount-coin), res)
            dict1[amount] = res
            return dict1[amount]
        res1 = dfs(amount)
        return res1 if res1!=math.inf else -1