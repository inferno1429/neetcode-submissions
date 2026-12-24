class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_w = float("inf")
        left = 0
        sumi = 0
        for right in range(len(nums)):
            sumi+=nums[right]
            while sumi >= target:
                min_w = min(min_w,(right-left+1))
                sumi-=nums[left]
                left+=1
        return min_w if min_w != float("inf") else 0


        