class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        dict1 = {}
        max_cntf = 0
        max_cnt = 0
        for r in range(len(s)):
            dict1[s[r]] = dict1.get(s[r], 0)+1
            max_cntf = max(max_cntf, dict1[s[r]])
            while max_cntf+k < (r-l+1):
                dict1[s[l]]-=1
                l+=1
            max_cnt = max(max_cnt, (r-l+1))
        return max_cnt