class Solution:
    def maxArea(self, nums: List[int]) -> int:

        i = 0
        j = len(nums)-1
        area = 0
        while i < j:
            height = j - i
            width = min(nums[i],nums[j])
            area = max(area,width*height)
            if nums[i]<nums[j]:
                i = i +1
            else: j = j -1
        return area
        