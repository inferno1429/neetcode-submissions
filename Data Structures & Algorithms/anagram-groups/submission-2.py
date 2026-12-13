class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = {}
        for s in strs:
            key = ''.join(sorted(s))
            # print(key)
            if key not in ans:
                ans[key] = []
            ans[key].append(s)
        # print(ans)
        return list(ans.values())
        

        