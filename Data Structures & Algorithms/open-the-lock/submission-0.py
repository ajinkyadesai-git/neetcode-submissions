class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        dead = set(deadends)                           # walls
        if "0000" in dead:                             # stuck from the start
            return -1
        q = deque([("0000", 0)])                       # (code, moves)
        seen = {"0000"}
        while q:
            code, moves = q.popleft()                  # "0000", 0
            if code == target:                         # "0202" at moves 6
                return moves
            for i in range(4):                         # each wheel
                d = int(code[i])
                for step in (1, -1):                   # turn up or down
                    nd = (d + step) % 10               # 0 - 1 → 9
                    nxt = code[:i] + str(nd) + code[i+1:]   # "1000", "9000", ...
                    if nxt not in seen and nxt not in dead:
                        seen.add(nxt)                  # mark when added
                        q.append((nxt, moves + 1))
        return -1                                      # target never reached