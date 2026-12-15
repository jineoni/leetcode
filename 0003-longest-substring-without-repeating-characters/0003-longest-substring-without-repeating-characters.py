class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        if len(s) == 1:
            return 1
        
        substring = set()
        left, right = 0, 0
        longest = 0
        while right < len(s):
            while s[right] in substring:
                substring.remove(s[left])
                left += 1
            substring.add(s[right])
            right += 1
            longest = max(longest, right - left)
        return longest

