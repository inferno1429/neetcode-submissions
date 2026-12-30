class Solution:
    def findContentChildren(self, players: list[int], trainers: list[int]) -> int:
        i = 0
        j = 0
        count = 0
        players.sort()
        trainers.sort()

        while i < len(players) and j < len(trainers):
            if players[i] <= trainers[j]:
                count+=1
                i+=1
                j+=1
            elif players[i] > trainers[j]:
                j+=1
        return count
        