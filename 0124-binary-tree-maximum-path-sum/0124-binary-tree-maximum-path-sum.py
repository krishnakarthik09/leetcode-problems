# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,node,maxi):
        if not node:
            return 0
        lh=max(0,self.solve(node.left,maxi))
        rh=max(0,self.solve(node.right,maxi))
        maxi[0]=max(maxi[0],node.val+lh+rh)
        return node.val+max(lh,rh)
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxi=[float("-inf")]
        self.solve(root,maxi)
        return maxi[0]

        