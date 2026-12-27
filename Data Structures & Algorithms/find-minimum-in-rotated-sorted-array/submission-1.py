class Solution:
    def findMin(self, nums: List[int]) -> int:

        left = 0
        right = len(nums) - 1
        ans = nums[0]

        while left <= right:

            mid = (left + right) // 2

            condition = nums[mid] < nums[0]

            if condition:
                right = mid - 1
                ans = nums[mid]
            else:
                left = mid + 1
                

        return ans
        