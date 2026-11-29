class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        len1, len2 = len(text1), len(text2)
        dict1 = {}
        def dfs(i, j):
            if i == len1 or j == len2:
                return 0
            if (i, j) in dict1:
                return dict1[(i, j)]
            if text1[i] == text2[j]:
                res = 1+dfs(i+1, j+1)
            else:
                res = max(dfs(i+1, j), dfs(i, j+1))
            dict1[(i, j)] = res
            return res
        
        return dfs(0,0)
        
