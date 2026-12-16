class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        consecutive = 0
        cnt = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                consecutive = max(consecutive, cnt)
                cnt = 0
            else:
                cnt += 1
        consecutive = max(consecutive, cnt)
        return consecutive