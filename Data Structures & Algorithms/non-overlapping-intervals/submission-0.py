class Solution:
    def eraseOverlapIntervals(self, intervals):
        intervals.sort(key=lambda x: x[1])          # by END: [1,2] [2,3] [1,3] [3,4]
        removed = 0
        last_end = intervals[0][1]                  # keep the first: ends at 2
        for start, end in intervals[1:]:
            if start < last_end:                    # [1,3]: 1 < 3 → overlaps
                removed += 1                        # drop it (it ends later)
            else:
                last_end = end                      # keep it: 3, then 4
        return removed                              # 1