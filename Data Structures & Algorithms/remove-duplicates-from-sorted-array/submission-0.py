class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:


        replaceIndex = 0
        currentIndex = 0
        seen = {}
        k = 0

        while currentIndex < len(nums):

            if nums[currentIndex] not in seen:
                seen[nums[currentIndex]] = 1
                k += 1

                nums[replaceIndex] = nums[currentIndex]
                replaceIndex += 1

            currentIndex += 1

        return k
            
        