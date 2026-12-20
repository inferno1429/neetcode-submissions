class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        
        prefix = [0]*len(nums)
        prefix[0] = nums[0]
        
        for i in range(1,len(nums)):
            prefix[i] = nums[i] + prefix[i-1]
        seen = {}
        n = len(prefix)
        count  = 0
        for i in range(n):
            if prefix[i] == k:
                count += 1

            if prefix[i] - k in seen:
                count += seen[prefix[i] - k]

            if prefix[i] in seen:
                seen[prefix[i]] += 1
            else:
                seen[prefix[i]] = 1
        return count


        


        