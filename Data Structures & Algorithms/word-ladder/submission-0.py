class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        word_set = set(wordList)                       # O(1) "is it a word?"
        if endWord not in word_set:                    # target unreachable
            return 0
        q = deque([(beginWord, 1)])                    # (word, words so far)
        while q:
            word, steps = q.popleft()                  # ("cat",1), ("bat",2), ("bag",3)
            for i in range(len(word)):                 # each position
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    nxt = word[:i] + ch + word[i+1:]   # "bat", "bag", "sag" ...
                    if nxt == endWord:                 # "sag" from "bag"
                        return steps + 1               # 3 + 1 = 4
                    if nxt in word_set:
                        word_set.remove(nxt)           # mark visited
                        q.append((nxt, steps + 1))
        return 0                                       # never reached