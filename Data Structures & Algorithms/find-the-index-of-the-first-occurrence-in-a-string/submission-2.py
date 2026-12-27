class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        
        k = len(needle) 
        left = 0
        for right in range(len(haystack)):
            if right - left + 1 == k:
                if haystack[left:right+1] == needle:
                    return left
                left+=1
            elif right - left + 1 > k:
                left+=1
        return -1
                       



            
