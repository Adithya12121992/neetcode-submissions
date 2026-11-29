class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        i = 0
        dict1 = {}
        def dfs(i):
            if i==len(s):
                return True
            for word in wordDict:
                if i in dict1:
                    return dict1[i]
                if s[i] == word[0] and s[i:i+len(word)] == word:
                    if dfs(i+len(word)):
                        dict1[i] = True
                        return dict1[i]
            dict1[i] =  False
            return dict1[i]
        return dfs(0)