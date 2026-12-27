class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        h = {}

        for i in range(len(nums)):
            remaining = target - nums[i]

            if remaining in h:
                return [h[remaining], i]
            
            h[nums[i]] = i



