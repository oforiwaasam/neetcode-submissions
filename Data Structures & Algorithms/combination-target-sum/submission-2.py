class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        output, path = [], []
  
        def dfs(pathSum, i):
            if pathSum == target:
                output.append(path[:])
                return
            
            if pathSum > target:
                return
            
            for j in range(i, len(nums)): # 1, 2 j = 1
                path.append(nums[j]) # []
                pathSum += nums[j] # 0
                dfs(pathSum, j) # dfs(3, 1)
                pathSum -= path.pop() # 3
        
        dfs(0, 0)
        return output # [[2,3]]