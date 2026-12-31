class Solution:
    def rob(self, nums: List[int]) -> int:
        robbed = nums

        for i in range(1, len(nums)):
            if i == 1:
                robbed[i] = max(nums[i], nums[i  - 1])
            else:
                robbed[i] = max(nums[i] + nums[i - 2], nums[i - 1])

        return robbed[-1]
