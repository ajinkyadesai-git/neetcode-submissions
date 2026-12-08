class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        seen = {0: 1}                       # prefix sum → how many times seen (empty prefix)
        prefix = 0
        count = 0
        for n in nums:                      # 1, 2, 3
            prefix += n                     # running total: 1, 3, 6
            count += seen.get(prefix - k, 0)   # earlier prefixes that make a k-sum ending here
            seen[prefix] = seen.get(prefix, 0) + 1   # record this prefix AFTER counting
        return count                        # 2