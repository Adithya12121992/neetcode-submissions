class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_alpha = self.find_alpha(s1)
        l = 0
        interim_alpha = [0]*26
        for r, elem in enumerate(s2):
            if s1_alpha[ord(elem)-ord('a')]==0:
                interim_alpha = [0]*26
                l = r + 1 
                continue
            interim_alpha[ord(elem)-ord('a')]+=1
            while interim_alpha[ord(elem)-ord('a')] > s1_alpha[ord(elem)-ord('a')]:
                interim_alpha[ord(s2[l])-ord('a')]-=1
                l+=1
            if interim_alpha == s1_alpha:
                return True
        return False
        

    def find_alpha(self, s1):
        alpha = [0]*26
        for each_elem in s1:
            alpha[ord(each_elem)-ord('a')]+=1
        return alpha
        