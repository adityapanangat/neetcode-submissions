class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        freqs = {}

        for char in s1:
            freqs[char] = freqs.get(char, 0) + 1
        

        left = 0
        seen = {}

        for right in range(len(s2)):

            #update seen
            rightChar = s2[right]
            seen[rightChar] = seen.get(rightChar, 0) + 1

            #while this isn't a valid window
            while seen[rightChar] > freqs.get(rightChar, 0):
                leftChar = s2[left]
                seen[leftChar] -= 1
                left += 1
                
            
            #while window is valid
            if right - left + 1 == len(s1):
                return True
        
        return False



            