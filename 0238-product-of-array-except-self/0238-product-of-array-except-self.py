class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        
        # [1, 2, 3, 4]
        # [1, 2, 6, 24]
        # [24, 24, 12, 4]

        front = [nums[0]]
        reversed_nums = nums[::-1]
        back = [reversed_nums[0]]
        for i in range(1, len(nums)):
            front.append(front[-1] * nums[i])
            back.append(back[-1] * reversed_nums[i])

        back = back[::-1]

        ans = [back[1]]
        for i in range(1, len(nums)-1):
            ans.append(front[i-1] * back[i+1])
        ans.append(front[-2])

        return ans
        
        