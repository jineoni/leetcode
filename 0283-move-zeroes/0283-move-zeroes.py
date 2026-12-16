class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        pt = 0
        zero_cnt = 0
        while pt < len(nums):
            if nums[pt] == 0:
                if pt + zero_cnt == len(nums):
                    return
                zero_cnt += 1
                nums.pop(pt)
                nums.append(0)
            else:
                pt += 1