class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        res = {}
        
        for word in strs:
            letters = [0] * 26

            for char in word:
                letters[ord(char.lower()) - ord('a')] += 1
            
            if tuple(letters) not in res:
                res[tuple(letters)] = []
            
            res[tuple(letters)].append(word)
        
        return list(res.values())
        



                



        