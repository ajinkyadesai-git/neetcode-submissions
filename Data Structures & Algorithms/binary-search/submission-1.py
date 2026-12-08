class Solution:
    def search(self, nums: List[int], target: int) -> int:
         l, r = 0, len(nums) - 1           # whole list: 0..5
         while l <= r:                     # range not empty
            mid = (l + r) // 2            # 2, then 4
            if nums[mid] == target:       # 9 == 9
                return mid                # → 4
            if nums[mid] < target:        # 3 < 9: target is to the right
                l = mid + 1               # l = 3
            else:                         # too big: target is to the left
                r = mid - 1
         return -1                         # range empty → not found