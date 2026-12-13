class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen = {}
        for i in range(len(s)):
            if s[i] not in seen:
                seen[s[i]] = 1
            else:
                seen[s[i]]+=1
        for i in t:
            if i  not in s:
                return False
        for key , value in seen.items():
            if t.count(key) != value:
                return False
        return True
        



        
        