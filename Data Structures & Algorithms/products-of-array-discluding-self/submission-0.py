class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero_cnt = 0
        for num in nums:
            if num != 0:
                product*=num
            else:
                zero_cnt+=1
            
        if zero_cnt > 1 : return [0] * len(nums)
        ans = [0] * len(nums)
        for i in range(len(nums)):
            if zero_cnt: ans[i] = 0 if nums[i] else product
                
            else:
                ans[i] = product // nums[i]
        return ans

        


        