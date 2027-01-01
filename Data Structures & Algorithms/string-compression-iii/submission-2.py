class Solution:
    def compressedString(self, word: str) -> str:
        left = 0
        ans = ""
        first = word[0]

        for right in range(len(word)):

            if word[right]!=first or right - left == 9:
                ans += str(right-left) + first
                first = word[right]
                left = right
            if right == len(word)-1:
                ans+= str(right-left+1) + word[right]
        return ans