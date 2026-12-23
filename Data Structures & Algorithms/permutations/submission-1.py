class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        def backtracking(curr, seen):
            if len(curr) == len(nums):
                res.append(curr[:])
                return
    
            #possible combinations
            for i in range(len(nums)): # 2
                if nums[i] not in seen:
                    curr.append(nums[i]) # [1, 2, 3]
                    seen.add(nums[i]) # {1, 2, 3}
        
                    backtracking(curr, seen) # backtracking([1], {1}) backtracking([1,2], {1,2}) backtracking([1,2,3], {1,2,3})
        
                    curr.pop() # [1]
                    seen.remove(nums[i]) # {1}
    
    
        res = []
        seen = set()
        backtracking([], seen)
        return res # [[1,2,3]]