class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        pt1, pt2 = 0, 1
        k = 1
        while pt1 < pt2 and pt2 < len(nums):
            while pt2 < len(nums) and nums[pt1] == nums[pt2]:
                pt2 += 1
            if pt2 == len(nums):
                break
            nums[pt1+1], nums[pt2] = nums[pt2], nums[pt1+1]
            pt1 += 1
            pt2 += 1
            k += 1
        return k
        
        
            