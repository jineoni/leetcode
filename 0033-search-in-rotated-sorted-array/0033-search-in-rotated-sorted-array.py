class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left, right = 0, len(nums)-1
        while left <= right:
            mid = (left+right)//2
            if nums[mid] == target:
                return mid
            if nums[left] > nums[right]:
                if nums[mid] > nums[right]:
                    if nums[mid] > target >= nums[left]:
                        right = mid - 1
                    else:
                        left = mid + 1
                else:
                    if nums[mid] < target <= nums[right]:
                        left = mid + 1
                    else:
                        right = mid - 1
            else:
                if nums[mid] > target:
                    right = mid - 1
                else:
                    left = mid + 1
        return -1

# [4, 5, 6, 7, 0, 1, 2]
# [4, 5, 6, 0, 1, 2, 3]
# [5, 6, 0, 1, 2, 3, 4]
# [1, 2, 3, 4, 5, 6, 7]