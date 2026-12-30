class Solution:
    def longestPalindrome(self, s: str) -> str:
        length = 1
        string = s[0]
        for i in range(len(s)):
            for left, right in ((i, i), (i, i+1)):
                while left >= 0 and right < len(s) and s[left] == s[right]:
                    left -= 1
                    right += 1

                if right-left-1 > length:
                    string = s[left+1:right]
                    length = right-left-1
        
        return string