# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        bal = True
        def height(root: Optional[TreeNode]) -> int:
            if root is None:
                return 0
            return max(height(root.left) + 1, height(root.right) + 1)

        def dfs(root: Optional[TreeNode]):
            if root is None: 
                return
            nonlocal bal
            hl = height(root.left)
            hr = height(root.right)
            if abs(hl - hr) > 1:
                bal = False
            dfs(root.left)
            dfs(root.right)

        dfs(root)
        return bal
