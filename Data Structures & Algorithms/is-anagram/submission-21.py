class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alphs_s = [0]*26
        for each_s in s:
            alphs_s[ord(each_s)-ord('a')]+=1
        alphs_t = [0]*26
        for each_s in t:
            alphs_t[ord(each_s)-ord('a')]+=1
        return alphs_t == alphs_s