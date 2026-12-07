# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,node):
        if not node:
            return 0
        lh=self.solve(node.left)
        rh=self.solve(node.right)
        if abs(lh-rh)>1:
            return -1
        if lh==-1 or rh==-1:
            return -1
        return 1+max(lh,rh)
    def isBalanced(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        res=self.solve(root)
        return res!=-1
        
        