class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])

        parent = list(range(m * n))

        def find(x):
            while x != parent[x]:
                x = parent[x]
            return x
        
        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            if rootA != rootB:
                parent[rootA] = rootB
        
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    if 0 < i and grid[i-1][j] == "1":
                        union(i*n + j, (i-1)*n + j)
                    if 0 < j and grid[i][j-1] == "1":
                        union(i*n + j, i*n + (j-1))
                    if i < m-1 and grid[i+1][j] == "1":
                        union(i*n + j, (i+1)*n + j)
                    if j < n-1 and grid[i][j+1] == "1":
                        union(i*n + j, i*n + (j+1))

        island = set()
        for i in range(m):
            for j in range(n):
                if grid[i][j] == "1":
                    island.add(find(i*n + j))

        
        return len(island)