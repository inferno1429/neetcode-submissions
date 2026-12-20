class Solution:

    def removeDuplicates(self, nums: List[int]) -> int:

        dup = 0
        for i in range(len(nums)):
            if nums[i] != nums[dup]:
                dup+=1
                nums[i],nums[dup] = nums[dup],nums[i]
        return dup+1

        