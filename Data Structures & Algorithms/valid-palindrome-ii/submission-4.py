class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrome(string1):
            i, j=0, len(string1)-1
            while i<=j:
                if string1[i]!=string1[j]:
                    return False
                else:
                    i+=1
                    j-=1
            return True
        
        l, r = 0, len(s)-1
        while l<=r:
            if s[l]!=s[r]:
                return isPalindrome(s[l+1:r+1]) or isPalindrome(s[l:r])
            l+=1
            r-=1
        return True
