class Solution:
    def dfs(self, grid, x, y):
        m = len(grid)
        n = len(grid[0])

        if x < 0 or y < 0 or x >= m or y >= n or grid[x][y] == "0":
            return 
        
        grid[x][y] = "0"
        
        self.dfs(grid, x-1, y)
        self.dfs(grid, x, y-1)
        self.dfs(grid, x+1, y)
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









        # m = len(grid)
        # n = len(grid[0])

        # parent = list(range(m * n))

        # def find(x):
        #     while x != parent[x]:
        #         x = parent[x]
        #     return x
        
        # def union(a, b):
        #     rootA = find(a)
        #     rootB = find(b)

        #     if rootA != rootB:
        #         parent[rootA] = rootB
        
        # for i in range(m):
        #     for j in range(n):
        #         if grid[i][j] == "1":
        #             if 0 < i and grid[i-1][j] == "1":
        #                 union(i*n + j, (i-1)*n + j)
        #             if 0 < j and grid[i][j-1] == "1":
        #                 union(i*n + j, i*n + (j-1))
        #             if i < m-1 and grid[i+1][j] == "1":
        #                 union(i*n + j, (i+1)*n + j)
        #             if j < n-1 and grid[i][j+1] == "1":
        #                 union(i*n + j, i*n + (j+1))

        # island = set()
        # for i in range(m):
        #     for j in range(n):
        #         if grid[i][j] == "1":
        #             island.add(find(i*n + j))

        
        # return len(island)