class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        from collections import defaultdict

        words2_alpha = [0]*26

        for each_w2 in words2:
            alpha = self.find_alpha(each_w2)
            for i, elem in enumerate(alpha):
                words2_alpha[i] = max(words2_alpha[i], elem)
        res = []
        for w in words1:
            w1_alpha = self.find_alpha(w)
            flag = True
            for i in range(26):
                if words2_alpha[i]<=w1_alpha[i]:
                    continue
                else:
                    flag = False
            if flag:
                res.append(w)
        return  res


    def find_alpha(self, word):
        res = [0]*26
        for elem in word:
            res[ord(elem)-ord('a')]+=1
        return res