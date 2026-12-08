import heapq

class Solution:
    def minimumEffortPath(self, heights):
        rows, cols = len(heights), len(heights[0])
        heap = [(0, 0, 0)]                           # (effort, r, c)
        done = set()
        while heap:
            effort, r, c = heapq.heappop(heap)       # smallest effort so far
            if (r, c) == (rows - 1, cols - 1):
                return effort                        # first pop of the target = answer (2)
            if (r, c) in done:
                continue
            done.add((r, c))
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in done:
                    step = abs(heights[nr][nc] - heights[r][c])
                    heapq.heappush(heap, (max(effort, step), nr, nc))   # max, not +
        return 0