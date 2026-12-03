class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set, max_count = set(nums), 0
  
        for num in num_set: # 4:
            if (num - 1) not in num_set:
                count = 1 # 1
                for i in range(1, len(nums)):
                    if (num + i) in num_set:
                        count += 1 # 3
                    else:
                        break
                
                max_count = max(count, max_count) # 4
                
        return max_count