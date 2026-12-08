class Solution:
    def merge(self, intervals):
        intervals.sort(key=lambda x: x[0])         # by start: [1,3] [2,6] [8,10] [15,18]
        result = [intervals[0]]
        for start, end in intervals[1:]:
            last = result[-1]                      # last merged block
            if start <= last[1]:                   # 2 <= 3: overlaps
                last[1] = max(last[1], end)        # stretch → [1,6]
            else:                                  # 8 > 6: gap
                result.append([start, end])        # new block
        return result                              # [[1,6],[8,10],[15,18]]