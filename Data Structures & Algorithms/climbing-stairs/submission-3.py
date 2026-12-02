class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n

        prev, curr = 1, 1

        for i in range(n - 1):
            tmp = prev + curr
            prev = curr
            curr = tmp

        return curr