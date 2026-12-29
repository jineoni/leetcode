class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []
        candidates.sort()

        def backtrack(start, path, total):
            if total == target:
                ans.append(path[:])
                return
            if total > target:
                return
            for i in range(start, len(candidates)):
                if i > start and candidates[i] == candidates[i-1]:
                    continue
                path.append(candidates[i])
                total += candidates[i]
                backtrack(i+1, path, total)
                path.pop()
                total -= candidates[i]
        
        backtrack(0, [], 0)
        return ans
