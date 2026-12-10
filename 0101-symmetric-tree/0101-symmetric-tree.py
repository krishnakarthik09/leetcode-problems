# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,p,q):
        if not p or not q:
            return p==q
        return p.val==q.val and self.solve(p.left,q.right) and self.solve(p.right,q.left)
    def isSymmetric(self, root: TreeNode | None) -> bool:
        return self.solve(root.left,root.right)
        