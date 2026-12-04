class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dict1 = defaultdict(list)
        for elem in strs:
            alpha = [0]*26
            for each_s in elem:
                alpha[ord(each_s)-ord('a')]+=1
            dict1[tuple(alpha)].append(elem)
        return [x for _, x in dict1.items()]