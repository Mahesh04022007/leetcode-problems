# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        temp=head
        while temp!=None:
            if temp.val==val:
                head=temp.next
                temp=head
            elif temp.next!=None and temp.next.val==val:
                temp.next=temp.next.next#paste the address of node after deleted
            else:
                temp=temp.next
        
        return head


        