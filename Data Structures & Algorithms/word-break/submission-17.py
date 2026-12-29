class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        def dfs(i):
            if i == len(s):
                return True
            if i in memo:
                return memo[i]
            res = False
            for word in wordDict:
                if len(word)+i > len(s):
                    continue
                if s[i:i+len(word)]==word:
                    if dfs(i+len(word)):
                        res = True
            memo[i] = res
            return memo[i]
        return dfs(0) 
        