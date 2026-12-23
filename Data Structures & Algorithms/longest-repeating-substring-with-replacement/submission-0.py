class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left = 0
        seen = {}
        res = 0
        for right in range(len(s)):
            if s[right] in seen:
                seen[s[right]]+=1
            else:
                seen[s[right]] = 1
            if abs((right-left+1) - max(seen.values())) >k:
                
                seen[s[left]] -=1
                left+=1
            res = max(res,right-left+1)
        return res
            

        