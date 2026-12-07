# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        curr = head
        size = 0
        while curr:
            size += 1
            curr = curr.next
        
        dummy = ListNode(0)
        dummy.next = head

        target = size - n
        curr = dummy
        for _ in range(target):
            curr = curr.next
        
        curr.next = curr.next.next

        return dummy.next