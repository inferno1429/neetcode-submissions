class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        seen = {0:1}
        prefix = 0
        count  = 0
        n = len(nums)
        for i in range(n):
            prefix+=nums[i]

            if prefix - k in seen:
                count += seen[prefix - k]

            if prefix in seen:
                seen[prefix] += 1
            else:
                seen[prefix] = 1
        return count


        


        