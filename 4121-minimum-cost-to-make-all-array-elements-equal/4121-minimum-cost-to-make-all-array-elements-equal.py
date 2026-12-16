class Solution:
    def minCost(self, nums: list[int]) -> int:
        n = len(nums)
        left, right = 0, 0
        subs = []
        cost = float('inf')

        while left < n and right < n-1:
            if nums[right] == nums[right+1]:
                right += 1
            else:
                subs.append((left, right))
                left = right + 1
                right = left
        
        subs.append((left, right))
        # print(subs)

        for left, right in subs:
            if right == 0 or left == n - 1:
                continue
            cost = min(cost, left * nums[left] + (n-right-1) * nums[right])

        return cost

