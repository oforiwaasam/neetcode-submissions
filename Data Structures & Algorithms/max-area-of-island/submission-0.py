class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        maxArea = 0
  
  #PURPOSE: PATH TO COUNT UP LAND
        def dfs(r, c): # 0, 1
            # base case
            if r < 0 or c < 0 or r >= len(grid) or c >= len(grid[0]) or grid[r][c] == 0:
                return 0
            
            area = 1
            grid[r][c] = 0 # visited

            area += dfs(r + 1, c) 
            area += dfs(r - 1, c) 
            area += dfs(r, c + 1) 
            area += dfs(r, c - 1)
            return area
        
        #PURPOSE: COMPARE MAX_AREA ORIGINAL VS. NEW
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 1:
                    area = dfs(row, col) # dfs(0, 1)
                    maxArea = max(area, maxArea)
            
        return maxArea