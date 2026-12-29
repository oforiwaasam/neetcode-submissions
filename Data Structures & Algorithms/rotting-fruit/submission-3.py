class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue, fresh_count = deque(), 0
  
        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == 2:
                    queue.append((row, col, 0))
                elif grid[row][col] == 1:
                    fresh_count += 1
                
        if fresh_count == 0:
            return 0
            
        while queue:
            row, col, minute = queue.popleft()
            
            for r, c in [[0,1], [0,-1], [1,0], [-1,0]]:
                next_row = row + r
                next_col = col + c
                
                if next_col < len(grid[0]) and next_row < len(grid) and next_col >= 0 and next_row >= 0 and grid[next_row][next_col] == 1:
                    grid[next_row][next_col] = 2
                    queue.append((next_row, next_col, minute + 1))
                    fresh_count -= 1
                    
                    if fresh_count == 0:
                        return minute + 1
        
        return -1 