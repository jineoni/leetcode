class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right = 0, len(s)-1
        s = s.lower()
        while left < right:
            while left <= len(s)-1 and not s[left].isalnum():
                left += 1
            while right >= 0 and not s[right].isalnum():
                right -= 1
            if left > len(s)-1 or right < 0:
                return True
            elif s[left] == s[right]:
                left += 1
                right -= 1
            else:
                return False
        return True