class Solution:
    def hasAllCodes(self, s: str, k: int) -> bool:
        set1 = set()
        for elem in range(2**(k)):
            bin_elem = bin(elem)[2:]
            bin_elem = "0"*(k-len(bin_elem))+bin_elem
            set1.add(bin_elem)
        l =0 
        for r in range(len(s)):
            if r-l+1 > k:
                l+=1
            if s[l:r+1] in set1:
                set1.remove(s[l:r+1])
                l+=1
        return len(set1) == 0