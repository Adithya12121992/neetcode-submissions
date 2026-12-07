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
                    res = min(res, 1+dfs(amount-coin))
            memo[amount] = res
            return memo[amount]
        res = dfs(amount)
        return res if res!=math.inf else -1