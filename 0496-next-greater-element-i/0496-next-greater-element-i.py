class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        greater = {}
        stack = []

        for i in range(len(nums2)):
            while stack and stack[-1] < nums2[i]:
                greater[stack.pop()] = nums2[i]
            stack.append(nums2[i])
        
        ans = []
        for num1 in nums1:
            if num1 in greater:
                ans.append(greater[num1])
            else:
                ans.append(-1)
        return ans
            