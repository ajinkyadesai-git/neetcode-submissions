class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)                         # 4 edges → nodes 1..4
        parent = list(range(n + 1))            # [0,1,2,3,4]: everyone is their own boss

        def find(x):                           # walk up to the boss
            while parent[x] != x:
                parent[x] = parent[parent[x]]  # path halving: skip a level
                x = parent[x]
            return x                           # find(4) → 1 later

        for a, b in edges:                     # [1,2], [1,3], [3,4], [2,4]
            ra, rb = find(a), find(b)          # bosses of each end
            if ra == rb:                       # [2,4]: both bosses = 1
                return [a, b]                  # already connected → cycle edge
            parent[rb] = ra                    # merge: b's boss now reports to a's
        return []