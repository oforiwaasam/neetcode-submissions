class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1 or n == 2:
            return n

        prev1 = 1
        prev2 = 2

        for i in range(3, n + 1):
            if i == n:
                return prev1 + prev2
            curr = prev1 + prev2
            prev1 = prev2
            prev2 = curr

        return curr