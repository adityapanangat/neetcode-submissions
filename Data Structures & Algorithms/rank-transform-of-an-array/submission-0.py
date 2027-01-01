class Solution:
    def arrayRankTransform(self, arr: List[int]) -> List[int]:
        ranks = {}
        currentRank = 1

        for num in sorted(arr):
            if num not in ranks:
                ranks[num] = currentRank
                currentRank += 1
        

        for i in range(len(arr)):
            arr[i] = ranks[arr[i]]

        return arr


