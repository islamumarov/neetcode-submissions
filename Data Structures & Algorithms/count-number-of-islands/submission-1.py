class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        n, m = len(grid), len(grid[0])
        def dfs(i,j):
            if 0 <= i < n and 0 <= j < m and grid[i][j] == "1":
                grid[i][j] = "0"
                for i1, j1 in [[i,j+1], [i, j-1], [i-1,j], [i+1, j]]:
                    dfs(i1,j1)
        islands = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] == "1":
                    islands +=1
                    dfs(i,j)
        
        return islands


