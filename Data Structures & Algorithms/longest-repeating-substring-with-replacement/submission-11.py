class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        cnt = -math.inf
        dict1 = defaultdict(int)
        for r in range(len(s)):
            dict1[s[r]] += 1
            while max(dict1.values())+k < (r-l+1):
                dict1[s[l]] -= 1
                l+=1
            cnt = max(cnt, (r-l+1))
        return cnt
        
                

