class Solution:
    def findClosestElements(self, nums: List[int], k: int, x: int) -> List[int]:

        i =0
        j = len(nums)-1
        while j-i >= k:
            if abs(nums[i]-x) <= abs(nums[j]-x):
                j-=1
            else:
                i+=1
        return nums[i:j+1]

            



        




        