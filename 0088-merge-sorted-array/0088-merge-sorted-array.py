class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        pt1 = m-1
        pt2 = n-1
        write = m+n-1

        while pt1 >= 0 and pt2 >= 0:
            if nums1[pt1] > nums2[pt2]:
                nums1[write] = nums1[pt1]
                pt1 -= 1
                write -= 1
            else:
                nums1[write] = nums2[pt2]
                pt2 -= 1
                write -= 1
        
        while pt2 >= 0:
            nums1[write] = nums2[pt2]
            pt2 -= 1
            write -= 1
    
