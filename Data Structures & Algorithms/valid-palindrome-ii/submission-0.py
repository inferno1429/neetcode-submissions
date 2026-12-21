class Solution:
    def validPalindrome(self, s: str) -> bool:
        def is_plaindrome(i,j):
            while i < j:
                if s[i]!=s[j]:
                    return False
                i+=1
                j-=1
            return True
        i = 0
        j = len(s)-1
        while i < j:
            if s[i]!=s[j]:
                return is_plaindrome(i+1,j)  or is_plaindrome(i,j-1)
            i+=1
            j-=1
        return True
                
        