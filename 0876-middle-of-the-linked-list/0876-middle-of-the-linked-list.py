# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        cur = head
        size = 0
        while cur:
            size += 1
            cur = cur.next
        
        cur = head
        for _ in range(size//2):
            cur = cur.next
        return cur