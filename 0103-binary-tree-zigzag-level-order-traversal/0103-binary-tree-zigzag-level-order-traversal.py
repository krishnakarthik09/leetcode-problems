# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res=[]
        if not root:
            return res
        que=deque()
        que.append(root)
        direction=0
       
        while que:
            level=[]
            n=len(que)
            for _ in range(n):
                if direction%2==0:
                    node=que.popleft()
                    if node.left:
                        que.append(node.left)
                    if node.right:
                        que.append(node.right)
                else:
            
                    node=que.pop()
                    if node.right:
                        que.appendleft(node.right)
                    if node.left:
                        que.appendleft(node.left)
                level.append(node.val)
            direction+=1
            res.append(level)
        return res
                    
                

        