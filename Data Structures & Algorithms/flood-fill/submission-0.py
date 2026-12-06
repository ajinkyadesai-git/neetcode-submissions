class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        old = image[sr][sc]               # old = 1 (the color we're replacing)
        if old == color:                  # already that color → nothing to do
            return image                  # (without this, the loop never ends)
        rows, cols = len(image), len(image[0])   # 3, 3

        stack = [(sr, sc)]                # to-do list: [(1,1)]
        image[sr][sc] = color             # paint (1,1) when added

        while stack:
            r, c = stack.pop()            # take one painted cell
            for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):  # down, up, right, left
                if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == old:
                    image[nr][nc] = color         # paint it now
                    stack.append((nr, nc))        # check ITS neighbors later
        return image                      # [[2,2,2],[2,2,0],[2,0,1]]