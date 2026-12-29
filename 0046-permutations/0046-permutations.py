class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans = []

        def backtrack(permutation, s):
            if len(permutation) == len(nums):
                ans.append(permutation[:])
                return
            for i in range(len(nums)):
                if nums[i] in s:
                    continue
                permutation.append(nums[i])
                s.add(nums[i])
                backtrack(permutation, s)
                permutation.pop()
                s.remove(nums[i])
            
        backtrack([], set())
        return ans