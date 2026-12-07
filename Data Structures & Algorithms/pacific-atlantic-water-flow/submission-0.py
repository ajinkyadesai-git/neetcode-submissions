class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
         rows, cols = len(heights), len(heights[0])            # 2, 2

         def walk(starts):                                     # uphill from an ocean edge
            seen = set(starts)                                # edge cells already reach it
            stack = list(starts)                              # to-do list
            while stack:
                r, c = stack.pop()                            # e.g. (0,1), height 2
                for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                    if (0 <= nr < rows and 0 <= nc < cols
                            and (nr, nc) not in seen
                            and heights[nr][nc] >= heights[r][c]):   # 3 >= 2 → climb
                        seen.add((nr, nc))                    # mark when added
                        stack.append((nr, nc))
            return seen

         pac = walk([(0, c) for c in range(cols)] +            # top row
                   [(r, 0) for r in range(rows)])             # left column
         atl = walk([(rows-1, c) for c in range(cols)] +       # bottom row
                   [(r, cols-1) for r in range(rows)])        # right column
         return [list(cell) for cell in pac & atl]             # [[0,1],[1,0],[1,1]]