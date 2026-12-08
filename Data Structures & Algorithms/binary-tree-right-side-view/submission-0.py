# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        result = []
        q = deque([root])
        while q:
            size = len(q)                     # nodes on this level
            for i in range(size):
                node = q.popleft()
                if i == size - 1:             # last node on this level
                    result.append(node.val)   # 1, then 3, then 5
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        return result                         # [1, 3, 5]