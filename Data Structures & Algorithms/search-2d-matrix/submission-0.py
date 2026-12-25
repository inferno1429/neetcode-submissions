class Solution:
    def searchMatrix(self, nums: List[List[int]], target: int) -> bool:
        # 10
        # [[1,2,4,8],[10,11,12,13],[14,20,30,40]]
        for i in range(len(nums)):
            
                left , right = 0 , len(nums[0])-1
                while left <= right:
                    mid = (left+right)//2
                    if nums[i][mid] == target:
                        return True
                    elif nums[i][mid] < target:
                        left = mid +1 
                    else:
                        right = mid -1
        return False

        