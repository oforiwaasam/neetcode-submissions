class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[-1]

        rob1, rob2 = nums[0], max(nums[0], nums[1])

        for i in range(2, len(nums)):
            temp = rob1
            rob1 = rob2
            rob2 = max(nums[i] + temp, rob2)

        return rob2

