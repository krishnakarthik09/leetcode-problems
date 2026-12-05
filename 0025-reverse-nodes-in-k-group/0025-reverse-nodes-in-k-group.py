# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverse(self,head,target):
        prev=None
        node=head
        while node and node!=target:
            front=node.next
            node.next=prev
            prev=node
            node=front
        return prev
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        node=head
        prevend=None
        while node:
            temp=node
            rem=k
            while temp and rem>0:
                temp=temp.next
                rem-=1
            if rem>0:
                if prevend:
                    prevend.next=node
                return head
            Start=self.reverse(node,temp)
            if node==head:
                head=Start
            if prevend:
                prevend.next=Start
            prevend=node
            node=temp
        return head
        