# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        first = head
        
        while first and first.next and first.next.next:
            last = first
            while last.next:
                prev = last
                last = last.next
            
            nxt = first.next
            first.next = last
            last.next = nxt
            prev.next = None

            first = nxt
            nxt = first.next
        
        return head
