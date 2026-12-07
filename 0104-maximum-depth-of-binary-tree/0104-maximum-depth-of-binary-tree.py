# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    # def solve(self,node,depth):
    #     if not node:
    #         return depth
    #     maxi=float("-inf")
    #     maxi=max(maxi,self.solve(node.left,depth+1),self.solve(node.right,depth+1))
        
        # return maxi
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0
        lh=self.maxDepth(root.left)
        rh=self.maxDepth(root.right)
        return 1+max(lh,rh)
        