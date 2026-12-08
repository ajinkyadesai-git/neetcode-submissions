# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        height = {None: 0}                        # missing child → height 0
        best = 0
        stack = [(root, False)]                   # (node, children done?)
        while stack:
            node, done = stack.pop()
            if not node:                          # skip empty children
                continue
            if done:                              # 2nd visit: children finished
                l = height[node.left]             # node 2: l = 1
                r = height[node.right]            #         r = 1
                best = max(best, l + r)           # 2, later 3 at node 1
                height[node] = 1 + max(l, r)      # node 2: h = 2
            else:                                 # 1st visit: schedule children first
                stack.append((node, True))        # come back later
                stack.append((node.right, False))
                stack.append((node.left, False))
        return best                               # 3