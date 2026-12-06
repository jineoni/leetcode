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
        fast = head
        slow = head
        while fast and fast.next and fast.next.next:
            fast = fast.next.next
            slow = slow.next
        
        second = slow.next
        slow.next = None

        prev = None
        curr = second
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        
        first = head
        second = prev
        while second:
            temp1 = first.next
            temp2 = second.next

            first.next = second
            second.next = temp1

            first = temp1
            second = temp2


        return head
            


        # first = head
        
        # while first and first.next and first.next.next:
        #     last = first
        #     while last.next:
        #         prev = last
        #         last = last.next
            
        #     nxt = first.next
        #     first.next = last
        #     last.next = nxt
        #     prev.next = None

        #     first = nxt
        #     nxt = first.next
        
        # return head
