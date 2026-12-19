class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        seen = {}
        for num in nums:
            if num in seen:
                seen[num]+=1
            else:
                seen[num] = 1
        ans = []
        for key , value in seen.items():
            if value > len(nums)//3:
                ans.append(key)
        return ans
        