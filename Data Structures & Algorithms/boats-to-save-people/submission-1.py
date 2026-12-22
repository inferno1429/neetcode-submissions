class Solution:
    def numRescueBoats(self, nums: List[int], limit: int) -> int:
        i = 0
        j = len(nums)-1
        boat = 0
        nums.sort()
        while i <= j:
            if nums[i] + nums[j] <= limit:
                boat+=1
                i+=1
                j-=1
            elif nums[i] + nums[j] > limit:
                boat+=1
                j-=1
        return boat

            



        