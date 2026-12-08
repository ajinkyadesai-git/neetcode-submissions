class Solution:
    def insert(self, intervals, newInterval):
        result = []
        i, n = 0, len(intervals)
        start, end = newInterval                            # [4, 8]
        while i < n and intervals[i][1] < start:            # 1) ends before new starts
            result.append(intervals[i])                     # [1,2]
            i += 1
        while i < n and intervals[i][0] <= end:             # 2) overlaps new
            start = min(start, intervals[i][0])             # 3
            end = max(end, intervals[i][1])                 # 5 → 7 stays 8 → 10
            i += 1
        result.append([start, end])                         # [3,10]
        result.extend(intervals[i:])                        # 3) the rest: [12,16]
        return result