import math
class Solution:
    def minEatingSpeed(self, nums: List[int], h: int) -> int:
            left = 1
            right = max(nums) 
            while left < right:
                
                mid = (left+right)//2
                # k = nums[mid]
                hours = 0
                for num in nums:
                    hours+= math.ceil(num/mid)
                if hours <= h:
                    right = mid 
                else:
                    left = mid +1
            return left



            
                


        