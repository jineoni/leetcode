class Solution:
    def dfs(self, grid, x, y):
        m = len(grid)
        n = len(grid[0])

        if 0 > x or 0 > y or x >= m or y >= n or grid[x][y] == "0":
            return 
        
        grid[x][y] = "0"

        self.dfs(grid, x-1, y)
        self.dfs(grid, x+1, y)
        self.dfs(grid, x, y-1)
        self.dfs(grid, x, y+1)

    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])

        cnt = 0

        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    cnt += 1
                    self.dfs(grid, i, j)

        return cnt      