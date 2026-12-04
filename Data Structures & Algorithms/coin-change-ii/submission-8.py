class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        cnt = 0
        memo = {}
        def dfs(amount, i):
            if i == len(coins):
                return 0
            if amount == 0:
                return 1
            if (amount, i) in memo:
                return memo[(amount , i)]
            res = dfs(amount, i+1)
            if coins[i] <= amount:
                res+=dfs(amount-coins[i] , i)
            memo[(amount , i)] = res
            return res
        return dfs(amount , 0)