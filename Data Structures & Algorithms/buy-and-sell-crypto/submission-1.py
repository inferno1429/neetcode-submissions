class Solution:
    def maxProfit(self, nums: List[int]) -> int:
        left = 0
        profit = 0
        for right in range(1,len(nums)):
            if nums[left] > nums[right]:
                left = right
            else:
                profit = max(profit,nums[right] - nums[left])
        return profit
        