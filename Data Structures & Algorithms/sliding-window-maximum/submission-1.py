from collections import deque
from typing import List

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        dq = deque()
        left = 0
        ans = []

        for right in range(len(nums)):

            while dq and nums[dq[-1]] < nums[right]:
                dq.pop()

            dq.append(right)

            if right - left + 1 > k:
                left += 1

            if dq and dq[0] < left:
                dq.popleft()

            if right - left + 1 == k:
                ans.append(nums[dq[0]])

        return ans