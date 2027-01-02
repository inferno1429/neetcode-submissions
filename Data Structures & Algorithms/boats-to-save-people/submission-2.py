class Solution:
    def numRescueBoats(self, nums: List[int], limit: int) -> int:
        nums.sort()
        boat =0
        left= 0
        right = len(nums)-1
        while left <= right:
            total = nums[left] + nums[right]
            if total <= limit :
                boat+=1
                left+=1
                right-=1
            elif total > limit:
                boat+=1
                right-=1
        return boat

        
        