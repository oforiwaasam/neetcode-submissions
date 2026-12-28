class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        output, path = [], []
  
        def dfs(pathSum, i):
            if pathSum == target:
                output.append(path[:])
                return
            
            if pathSum > target:
                return
            
            for j in range(i, len(nums)): 
                path.append(nums[j])
                pathSum += nums[j] 
                dfs(pathSum, j) 
                pathSum -= path.pop() 
        
        dfs(0, 0)
        return output 