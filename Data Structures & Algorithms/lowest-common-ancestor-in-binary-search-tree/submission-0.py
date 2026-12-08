# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        node = root
        while node:
            if p.val < node.val and q.val < node.val:     # both on the left
                node = node.left
            elif p.val > node.val and q.val > node.val:   # both on the right
                node = node.right
            else:                                         # split, or node is p/q
                return node                               # LCA