class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        s1_alpha = [0]*26
        for elem in s1:
            s1_alpha[ord(elem)-ord('a')]+=1
        
        l = 0
        s2_alpha = [0]*26
        for r in range(len(s2)):
            if r<len(s1):
                s2_alpha[ord(s2[r])-ord('a')]+=1
            else:
                if s1_alpha == s2_alpha:
                    return True
                else:
                    s2_alpha[ord(s2[l])-ord('a')]-=1
                    l+=1
                s2_alpha[ord(s2[r])-ord('a')]+=1
        return s1_alpha == s2_alpha