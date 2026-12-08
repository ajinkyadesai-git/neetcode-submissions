# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if not root:                                   # empty tree → nothing to do
            return None
        stack = [root]                                 # to-do: [1]
        while stack:
            node = stack.pop()                         # 1, then 2 or 3 ...
            node.left, node.right = node.right, node.left   # swap children
            if node.left:                              # push children to visit later
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return root                                    # same root, now mirrored