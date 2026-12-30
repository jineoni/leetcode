class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        mapping = {'2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl', '6': 'mno',
                   '7': 'pqrs', '8': 'tuv', '9': 'wxyz'}
        
        ans = []

        def backtrack(start, path):
            if len(path) == len(digits):
                ans.append(path[:])
                return
            for c in mapping[digits[start]]:
                backtrack(start+1, path + c)
        
        backtrack(0, "")
        return ans