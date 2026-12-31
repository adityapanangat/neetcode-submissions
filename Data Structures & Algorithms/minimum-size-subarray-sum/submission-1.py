class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:

        res = float("inf")
        left = 0
        currentSum = 0

        for right in range(len(nums)):

            currentSum += nums[right]

            while currentSum >= target:
                res = min(res, right - left + 1)
                currentSum -= nums[left]
                left += 1
                
        return res if res != math.inf else 0
            




        