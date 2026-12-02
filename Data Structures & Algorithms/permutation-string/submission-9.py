class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        alpha_s1 = [0]*26
        for elem in s1:
            alpha_s1[ord(elem)-ord('a')]+=1
        l,r=0,0
        alpha_s2 = [0]*26
        for r in range(len(s1)):
            alpha_s2[ord(s2[r])-ord('a')]+=1
        if alpha_s1 == alpha_s2:
            return True
        for r in range(len(s1), len(s2)):
            alpha_s2[ord(s2[l])-ord('a')]-=1
            l+=1
            alpha_s2[ord(s2[r])-ord('a')]+=1
            if alpha_s1 == alpha_s2:
                return True
        return False

