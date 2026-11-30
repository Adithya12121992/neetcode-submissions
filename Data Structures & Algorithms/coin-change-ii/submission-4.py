class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        self.count = 0
        dict1 = {}
        def dfs(amount, i):
            if amount == 0:
                return 1
            if i == len(coins):
                return 0
            if (amount, i) in dict1:
                return dict1[(amount, i)]
            res = dfs(amount , i+1)
            if amount >= coins[i]:
                res += dfs(amount-coins[i], i)
            dict1[(amount, i)] = res
            return dict1[(amount, i)]
        return dfs(amount, 0)