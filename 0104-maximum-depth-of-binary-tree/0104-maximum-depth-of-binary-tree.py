# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,node,depth):
        if not node:
            return depth
        maxi=float("-inf")
        maxi=max(maxi,self.solve(node.left,depth+1),self.solve(node.right,depth+1))
        
        return maxi
    def maxDepth(self, root: TreeNode | None) -> int:
        return self.solve(root,0)
        