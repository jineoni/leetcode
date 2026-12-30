class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0
        subset = set()
        left = 0
        length = 0

        for right in range(len(s)):
            while s[right] in subset:
                subset.remove(s[left])
                left += 1
            subset.add(s[right])
            maxLength = max(maxLength, right - left + 1)
        
        return maxLength

                