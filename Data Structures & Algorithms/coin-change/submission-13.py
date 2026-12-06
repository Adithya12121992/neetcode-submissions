class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}
        def dfs(amount):
            if amount == 0:
                return 0
            if amount in memo:
                return memo[amount]
            res = math.inf
            for coin in coins:
                if coin <=amount:
                    res = min(1 + dfs(amount-coin), res)
            memo[amount] = res
            return res
        res = dfs(amount)
        return res if res!=math.inf else -1
            
