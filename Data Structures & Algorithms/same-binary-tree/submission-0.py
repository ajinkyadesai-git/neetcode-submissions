# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p, q):
        stack = [(p, q)]                          # compare matching positions
        while stack:
            a, b = stack.pop()
            if not a and not b:                   # both empty → fine
                continue
            if not a or not b:                    # only one empty → shapes differ
                return False
            if a.val != b.val:                    # different values
                return False
            stack.append((a.left, b.left))        # left with left
            stack.append((a.right, b.right))      # right with right
        return True                               # every pair matched