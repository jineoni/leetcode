class Solution:
    def partition(self, s: str) -> list[list[str]]:
        ans = []

        def backtrack(start, path):
            if start == len(s):
                ans.append(path[:])
                return
            
            for i in range(start, len(s)):
                subs = s[start:i+1]
                if subs == subs[::-1]:
                    path.append(subs)
                    backtrack(i+1, path)
                    path.pop()
            
        backtrack(0, [])
        return ans