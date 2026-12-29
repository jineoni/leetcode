class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])

        dr = (1, 0, -1, 0)
        dc = (0, 1, 0, -1)

        visited = set()

        def backtrack(r, c, idx):
            if board[r][c] != word[idx]:
                return False
            if idx == len(word) - 1:
                return True

            visited.add((r, c))

            for i in range(4):
                nr = r + dr[i]
                nc = c + dc[i]

                if 0 <= nr < m and 0 <= nc < n:
                    if (nr, nc) in visited:
                        continue
                    if backtrack(nr, nc, idx + 1):
                        return True

            visited.remove((r, c))
            return False

        for r in range(m):
            for c in range(n):
                if backtrack(r, c, 0):
                    return True

        return False