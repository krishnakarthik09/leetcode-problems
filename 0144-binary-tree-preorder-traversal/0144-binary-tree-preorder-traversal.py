# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: TreeNode | None) -> list[int]:
        node=root
        st=[]
        res=[]
        while True:
            if node:
                st.append(node)
                res.append(node.val)
                node=node.left
            else:
                if not st:
                    break
                node=st[-1]
                st.pop()
                node=node.right
        return res

        