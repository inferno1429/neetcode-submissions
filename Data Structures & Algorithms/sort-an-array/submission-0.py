class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:

        def merge(nums, low, mid, high):
            left = []
            right = []

            n1 = mid - low + 1
            n2 = high - mid

            for i in range(n1):
                left.append(nums[low + i])

            for j in range(n2):
                right.append(nums[mid + 1 + j])

            i = 0
            j = 0
            k = low

            while i < n1 and j < n2:
                if left[i] <= right[j]:
                    nums[k] = left[i]
                    i += 1
                else:
                    nums[k] = right[j]
                    j += 1
                k += 1

            while i < n1:
                nums[k] = left[i]
                i += 1
                k += 1

            while j < n2:
                nums[k] = right[j]
                j += 1
                k += 1

        def mergeSort(nums, left, right):
            if left < right:
                mid = (left + right) // 2

                mergeSort(nums, left, mid)
                mergeSort(nums, mid + 1, right)

                merge(nums, left, mid, right)

        mergeSort(nums, 0, len(nums) - 1)

        return nums