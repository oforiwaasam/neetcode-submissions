class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def backtracking(curr, i, seen):
            if len(curr) == len(nums):
                res.append(curr[:])
                return
    
            #possible combinations
            for j in range(len(nums)): # 2
                if nums[j] not in seen:
                    curr.append(nums[j]) # [1, 2, 3]
                    seen.add(nums[j]) # {1, 2, 3}
        
                    backtracking(curr, j + 1, seen) # backtracking([1], 1, {1}) backtracking([1,2], 2, {1,2}) backtracking([1,2,3], 3, {1,2,3})
        
                    curr.pop() # [1]
                    seen.remove(nums[j]) # {1}
    
    
        res = []
        seen = set()
        backtracking([], 0, seen)
        return res # [[1,2,3]]