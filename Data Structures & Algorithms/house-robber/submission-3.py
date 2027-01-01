class Solution:
    def rob(self, nums: List[int]) -> int:
        robbed = nums.copy()

        for i in range(1, len(nums)):
            if i == 1:
                robbed[i] = max(robbed[i], robbed[i  - 1])
            else:
                robbed[i] = max(robbed[i] + robbed[i - 2], robbed[i - 1])

        return robbed[-1]
