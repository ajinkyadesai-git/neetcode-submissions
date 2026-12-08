# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        stack = [(root, float("-inf"), float("inf"))]   # (node, low, high)
        while stack:
            node, low, high = stack.pop()
            if not node:                                # empty child: fine
                continue
            if not (low < node.val < high):             # 4 not in (5, inf) → False
                return False
            stack.append((node.left, low, node.val))    # left: must be < node
            stack.append((node.right, node.val, high))  # right: must be > node
        return True