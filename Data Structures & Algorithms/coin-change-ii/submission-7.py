class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dict1 = {}
        def dfs(total, i):
            if total == 0:
                return 1
            if i==len(coins):
                return 0
            if (total, i) in dict1:
                return dict1[(total, i)]
            res = dfs(total, i+1)
            if coins[i]<=total:
                res += dfs(total-coins[i], i)
            dict1[(total, i)] = res
            return res
        return dfs(amount, 0)