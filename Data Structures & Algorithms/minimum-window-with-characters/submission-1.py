class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t):
            return ""
        
        # String t operation
        count = float('inf')
        seen_t = {}
        for i in t:
            seen_t[i] = seen_t.get(i,0)+1
        
        # String s operation
        seen_s = {}
        ans = ""
        left = 0
        have = 0
        need= len(seen_t)
        for right in range(len(s)):
            if s[right] in seen_t:
                seen_s[s[right]] = seen_s.get(s[right],0)+1
                if seen_s[s[right]] == seen_t[s[right]]:
                    have+=1
            while have == need:
                if (right-left+1) < count :
                    count = (right-left+1)
                    ans = s[left:right+1]
                if s[left] in seen_t:
                    if seen_s[s[left]] == seen_t[s[left]]:
                        have-=1
                    seen_s[s[left]]-=1
                left+=1
        return ans
            
        