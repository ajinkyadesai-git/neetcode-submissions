class Solution:
    def climbStairs(self, n):
        if n <= 2:
            return n                      # 1 way for 1 step, 2 ways for 2 steps
        two, one = 1, 2                   # ways to reach step 1, step 2
        for _ in range(3, n + 1):         # steps 3..n
            two, one = one, one + two     # new = (i−1) + (i−2): 3, 5, 8
        return one                        # 8