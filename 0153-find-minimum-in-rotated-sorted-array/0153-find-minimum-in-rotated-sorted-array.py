class Solution:
    def findMin(self, nums: list[int]) -> int:
        left, right = 0, len(nums)-1
        while left < right:
            mid = (left+right)//2
            if nums[left] > nums[right]:
                if nums[mid] > nums[right]:
                    left = mid + 1
                else:
                    right = mid
            else:
                return nums[left]
        return nums[left]



# [5, 6, 0, 1, 2, 3, 4]
# [11, 13, 15, 17]