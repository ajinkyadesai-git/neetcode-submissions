class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])   # 3, 3
        q = deque()                            # queue of rotten oranges
        fresh = 0
        for r in range(rows):                  # first pass: find all starts
            for c in range(cols):
                if grid[r][c] == 2:
                    q.append((r, c))           # q = [(0,0)]
                elif grid[r][c] == 1:
                    fresh += 1                 # fresh = 6

        minutes = 0
        while q and fresh > 0:                 # stop when nothing fresh is left
            for _ in range(len(q)):            # ONE minute = only oranges in q now
                r, c = q.popleft()             # take from the FRONT
                for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                    if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                        grid[nr][nc] = 2       # it rots now
                        fresh -= 1             # one fewer fresh orange
                        q.append((nr, nc))     # it spreads NEXT minute
            minutes += 1                       # 1, 2, 3, 4
        return minutes if fresh == 0 else -1   # 4 (or -1 if some never rot)