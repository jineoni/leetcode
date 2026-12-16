class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        h = {}
        for i, num in enumerate(nums):
            if target-num in h:
                return [h[target-num], i]
            h[num] = i
        return [-1, -1]