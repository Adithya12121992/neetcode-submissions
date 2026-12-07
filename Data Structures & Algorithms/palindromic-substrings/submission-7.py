class Solution:
    def countSubstrings(self, s: str) -> int:
        self.res = 0

        def dfs(left, right):
            while left>=0 and right<=len(s)-1  and s[left] == s[right]:
                self.res+=1
                left-=1
                right+=1
        for idx in range(len(s)):
            dfs(idx, idx)
            dfs(idx, idx+1)
        return self.res

                

            