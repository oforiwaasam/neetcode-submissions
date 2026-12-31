class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1, rob2 = 0, 0

        for n in nums: # 3
            temp = max(n + rob1, rob2) # 4
            rob1 = rob2 # 4
            rob2 = temp # 4

        return rob2