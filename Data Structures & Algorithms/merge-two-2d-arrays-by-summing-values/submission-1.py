class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        i = 0
        j = 0
        ans = []
        while i < len(nums1) and j < len(nums2):
            id1 = nums1[i][0]
            val1 = nums1[i][1]
            id2 = nums2[j][0]
            val2 = nums2[j][1]
            if id1 == id2:
                ans.append([id1,val1+val2])
                i+=1
                j+=1
            elif id1 < id2:
                ans.append(nums1[i])
                i+=1
            if id1 > id2:
                ans.append(nums2[j])
                j+=1
            
        while i < len(nums1):
            ans.append(nums1[i])
            i+=1
        while j < len(nums2):
            ans.append(nums2[j])
            j+=1
        return ans

        
