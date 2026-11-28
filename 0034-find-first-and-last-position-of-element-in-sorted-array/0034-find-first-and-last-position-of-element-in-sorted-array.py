class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        pt1, pt2 = -1, -1
        for i in range(2):
            left, right = 0, len(nums)-1
            while left <= right:
                mid = (left+right)//2
                if nums[mid] > target:
                    right = mid-1
                elif nums[mid] < target:
                    left = mid+1
                else:
                    if i == 0:
                        if mid == 0 or nums[mid] != nums[mid-1]:
                            pt1 = mid
                            break
                        else:
                            right = mid-1
                    else:
                        if mid == len(nums)-1 or nums[mid] != nums[mid+1]:
                            pt2 = mid
                            break
                        else:
                            left = mid+1
        return [pt1, pt2]
        