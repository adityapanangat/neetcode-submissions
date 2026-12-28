class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """

        l1 = len(nums1) - n - 1
        l2 = len(nums2) - 1

        for i in range(len(nums1) - 1, -1, -1):

            if l1 < 0:
                nums1[i] = nums2[l2]
                l2 -= 1
                continue
            elif l2 < 0:
                nums1[i] = nums1[l1]
                l1 -= 1
                continue

            if nums1[l1] >= nums2[l2]:
                nums1[i] = nums1[l1]
                l1 -= 1
            else:
                nums1[i] = nums2[l2]
                l2 -= 1
        
        
            
            

        