class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)                        # speeds 1..11
        ans = r                                     # max speed always works
        while l <= r:
            k = (l + r) // 2                        # guess a speed: 6, 3, 4
            hours = sum((p + k - 1) // k for p in piles)   # ceil(p / k) per pile
            if hours <= h:                          # fits (8 <= 8)
                ans = k                             # remember it
                r = k - 1                           # try slower
            else:
                l = k + 1                           # too slow → go faster
        return ans                                  # 4