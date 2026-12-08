# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []                         # empty tree → []
        result = []
        q = deque([root])
        while q:
            level = []                        # values of THIS level
            for _ in range(len(q)):           # exactly one level (see #22)
                node = q.popleft()
                level.append(node.val)        # [2] → [2, 3]
                if node.left:
                    q.append(node.left)       # next level, left first
                if node.right:
                    q.append(node.right)
            result.append(level)              # [[1], [2, 3], ...]
        return result