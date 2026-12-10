# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverse(self,head):
        if not head  or not head.next:
            return head
        
        prev=None
        temp=head
        while temp:
            front=temp.next
            temp.next=prev
            prev=temp
            temp=front
        return prev
    def isPalindrome(self, head: ListNode | None) -> bool:
        if not head or not head.next:
            return True
        slow=head
        fast=head
        while fast.next and fast.next.next:
            slow=slow.next
            fast=fast.next.next
        newhead=self.reverse(slow.next)
        first=head
        second=newhead
        while second:
            if first.val!=second.val:
                self.reverse(newhead)
                return False
            first=first.next
            second=second.next
        self.reverse(newhead)
        return True

        
        
        