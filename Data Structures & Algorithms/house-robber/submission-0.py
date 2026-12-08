class Solution:
    def rob(self, nums: List[int]) -> int:
        prev2, prev1 = 0, 0                       # best up to i−2, best up to i−1
        for money in nums:                        # 2, 7, 9, 3, 1
            take = prev2 + money                  # rob this house: 2 + 9 = 11
            skip = prev1                          # skip it: 7
            prev2, prev1 = prev1, max(take, skip) # slide forward: best so far 11
        return prev1                              # 12