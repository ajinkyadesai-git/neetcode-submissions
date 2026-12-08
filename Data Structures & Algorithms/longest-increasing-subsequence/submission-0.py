class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [1] * len(nums)                       # every number alone is length 1
        for i in range(len(nums)):
            for j in range(i):                     # every earlier number
                if nums[j] < nums[i]:              # can extend that chain
                    dp[i] = max(dp[i], dp[j] + 1)  # 7: max over 2(1), 5(2), 3(2) → 3
        return max(dp)                             # 4