class Solution:
    def solve(self, board: List[List[str]]) -> None:
        rows, cols = len(board), len(board[0])                 # 4, 4

        # step 1: collect border O's
        stack = []
        for r in range(rows):
            for c in range(cols):
                on_border = r in (0, rows-1) or c in (0, cols-1)
                if on_border and board[r][c] == "O":
                    board[r][c] = "T"                          # (3,1) → T (safe)
                    stack.append((r, c))

        # mark every O connected to them
        while stack:
            r, c = stack.pop()                                 # (3,1)
            for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O":
                    board[nr][nc] = "T"                        # mark when added
                    stack.append((nr, nc))                     # (2,1) is X → nothing

        # step 2: flip
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"                          # trapped: (1,1),(1,2),(2,2)
                elif board[r][c] == "T":
                    board[r][c] = "O"                          # safe: (3,1)