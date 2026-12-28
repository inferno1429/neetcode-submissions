class Solution:
    def validWordAbbreviation(self, word: str, abbr: str) -> bool:
        i = 0
        j = 0

        while i < len(word) and j < len(abbr):

            if abbr[j] == '0':
                return False

            digit = 0

            while j < len(abbr) and abbr[j].isdigit():
                digit = digit * 10 + int(abbr[j])
                j += 1

            i += digit

            if i >= len(word):
                return i == len(word) and j == len(abbr)

            if j == len(abbr):
                break

            if word[i] != abbr[j]:
                return False

            i += 1
            j += 1

        return i == len(word) and j == len(abbr)