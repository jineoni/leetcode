class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans = []

        def backtrack(start, permutation):
            if len(permutation) == len(nums):
                ans.append(permutation[:])
                return
            for i in range(start, len(nums)):
                if nums[i] in set(permutation):
                    continue
                permutation.append(nums[i])
                backtrack(0, permutation)
                permutation.pop()
            
        backtrack(0, [])
        return ans