class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        n = len(needle)
        for i in range(len(haystack)-n+1):
            for j in range(n):
                if haystack[i+j] != needle[j]:
                    break
            else:
                return i
        return -1