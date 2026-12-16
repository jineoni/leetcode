from collections import deque

class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        queue = deque()
        m = len(grid)
        n = len(grid[0])

        dr = [1, 0, -1, 0]
        dc = [0, 1, 0, -1]

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    queue.append((0, i, j))
        
        maxtime = 0
        while queue:
            t, r, c = queue.popleft()
            maxtime = max(maxtime, t)
            for k in range(4):
                nr = r + dr[k]
                nc = c + dc[k]
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    queue.append((t+1, nr, nc))
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1
        
        return maxtime
