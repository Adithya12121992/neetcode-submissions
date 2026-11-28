class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_alpha = [0]*26
        interim_alpha = [0]*26
        l = 0
        for elem in s1:
            s1_alpha[ord(elem)-ord('a')]+=1
        
        for r, elem in enumerate(s2):
            index_to_search = ord(elem)-ord('a')
            if s1_alpha[index_to_search] == 0:
                interim_alpha = [0]*26
                l = r+1
                continue
            interim_alpha[index_to_search]+=1
            while interim_alpha[index_to_search] > s1_alpha[index_to_search]:
                interim_alpha[ord(s2[l])-ord('a')]-=1
                l+=1
            if interim_alpha == s1_alpha:
                return True
        return False