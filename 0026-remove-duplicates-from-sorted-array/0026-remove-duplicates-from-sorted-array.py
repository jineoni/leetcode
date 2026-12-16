class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        left, right = 0, 1
        k = 1

        while right < len(nums):
            if nums[left] != nums[right]:
                left += 1
                nums[left], nums[right] = nums[right], nums[left]
                k += 1
            right += 1
        
        return k