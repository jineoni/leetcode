class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        
        visited = [0] * (m*n)
        cnt = 0

        dr = (1, 0, -1, 0)
        dc = (0, 1, 0, -1)

        def dfs(r, c):
            visited[n*r + c] = 1
            grid[r][c] = 0
            for i in range(4):
                nr = r + dr[i]
                nc = c + dc[i]
                if 0<=nr<m and 0<=nc<n and grid[nr][nc] == '1':
                    dfs(nr, nc)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1' and not visited[i*n + j]:
                    cnt += 1
                    dfs(i, j)

        return cnt
