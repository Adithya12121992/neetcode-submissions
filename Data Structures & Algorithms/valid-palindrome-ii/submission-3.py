class Solution:
    def validPalindrome(self, s: str) -> bool:
        def is_palindrome(string1):
            i , j = 0, len(string1)-1
            while i<j:
                if string1[i]!=string1[j]:
                    return False
                i+=1
                j-=1
            return True
        l, r = 0, len(s)-1
        while l<r:
            if s[l]!=s[r]:
                print(s[l:r]) # shrink right 
                print(s[l+1:r+1]) # shrink left
                return is_palindrome(s[l:r]) or is_palindrome(s[l+1:r+1])
            l+=1
            r-=1
        return True