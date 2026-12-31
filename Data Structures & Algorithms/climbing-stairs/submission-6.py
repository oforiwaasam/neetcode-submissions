class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1 or n == 2:
            return n

        dp = [0] * n
        dp[1] = 1
        dp[2] = 2
        
        for i in range(3, n + 1):
            if i == n:
                return dp[n - 1] + dp[n - 2]
            dp[i] = dp[i - 1] + dp[i - 2]
            