from functools import lru_cache
class Solution:
    def countSubstrings(self, s: str) -> int:
        # the idea is to have a set of result
        # no iterate through each elem in s and start from index i and go i+1 and i-1 and check both are palindromes 
        self.cnt = 0
        @lru_cache(maxsize=None)
        def get_palindrome(i, j):
            while i>=0 and j<len(s) and s[i]==s[j]:
                self.cnt+=1
                i-=1
                j+=1
            else:
                return
        for idx, elem in enumerate(s):
            get_palindrome(idx, idx)
            get_palindrome(idx, idx+1)
        return self.cnt