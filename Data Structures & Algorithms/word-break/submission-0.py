class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        ok = [False] * (len(s) + 1)
        ok[0] = True                                   # empty prefix
        for i in range(1, len(s) + 1):                 # end position 1..8
            for w in wordDict:                         # try each word as the LAST piece
                start = i - len(w)
                if start >= 0 and ok[start] and s[start:i] == w:
                    ok[i] = True                       # i=4 via "leet", i=8 via "code"
                    break                              # one way is enough
        return ok[len(s)]                              # True