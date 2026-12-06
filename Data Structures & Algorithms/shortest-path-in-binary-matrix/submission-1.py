class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        from collections import deque
class Solution:
    def shortestPathBinaryMatrix(self, grid):
        n = len(grid)                                   # n = 3
        if grid[0][0] == 1 or grid[n-1][n-1] == 1:      # start or end blocked
            return -1
        q = deque([(0, 0, 1)])                          # (row, col, length): start counts as 1
        grid[0][0] = 1                                  # mark visited (reuse the grid)
        dirs = [(-1,-1), (-1,0), (-1,1), (0,-1),
                (0,1), (1,-1), (1,0), (1,1)]            # all 8 directions
        while q:
            r, c, d = q.popleft()                       # (0,0,1), then (0,1,2) ...
            if r == n-1 and c == n-1:                   # popped the target (2,2)
                return d                                # → 4
            for dr, dc in dirs:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                    grid[nr][nc] = 1                    # mark when ADDED (no duplicates)
                    q.append((nr, nc, d + 1))           # one step further
        return -1                                       # target never reached