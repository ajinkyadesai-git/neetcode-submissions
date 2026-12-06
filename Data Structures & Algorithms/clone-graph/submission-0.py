"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:                          # empty graph → nothing to copy
            return None

        clones = {node: Node(node.val)}       # old node → its copy   {1: 1'}
        stack = [node]                        # to-do list: [1]

        while stack:
            cur = stack.pop()                 # pass 1: 1   pass 2: 2   pass 3: 3
            for nb in cur.neighbors:          # each neighbor of the original
                if nb not in clones:          # first time we see it?
                    clones[nb] = Node(nb.val) # make its copy:  2', later 3'
                    stack.append(nb)          # visit it later
                clones[cur].neighbors.append(clones[nb])   # connect copy → copy
                # pass 1: 1'→2'   pass 2: 2'→1', 2'→3'   pass 3: 3'→2'
        return clones[node]                   # the copy of the start node: 1'