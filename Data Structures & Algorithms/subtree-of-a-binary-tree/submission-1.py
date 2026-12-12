# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def isSameTree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
            if p is None and q is None:
                return True

            if p is None or q is None:
                return False

            if p.val != q.val:
                return False

            return (isSameTree(p.left, q.left) and
                    isSameTree(p.right, q.right))

        if root is None:
            return subRoot is None

        if not isSameTree(root, subRoot):
            return self.isSubtree(root.right, subRoot) or self.isSubtree(root.left, subRoot)
        
        return True