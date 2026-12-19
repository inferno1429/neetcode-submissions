class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_w = float("inf")
        sumi = 0
        left = 0
        for i in range(len(nums)):
            sumi += nums[i]
            while sumi >= target:
                min_w = min(i-left+1,min_w)
                sumi-=nums[left]
                left+=1
        return min_w if min_w != float("inf") else 0

        