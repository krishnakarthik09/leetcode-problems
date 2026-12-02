# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def solve(self,node,res):
        if not node:
            return 
        self.solve(node.left,res)
        self.solve(node.right,res)
        res.append(node.val)
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        res=[]
        self.solve(root,res)
        return res
        