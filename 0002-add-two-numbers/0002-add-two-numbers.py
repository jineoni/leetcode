# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        num1, num2 = 0, 0
        curr1, curr2 = l1, l2
        temp = 1
        while curr1:
            num1 += (curr1.val * temp)
            curr1 = curr1.next
            temp *= 10
        temp = 1
        while curr2:
            num2 += (curr2.val * temp)
            curr2 = curr2.next
            temp *= 10

        # print(num1, num2)
        ans = num1 + num2
        dummy = ListNode(0)
        head = dummy
        for _ in range(len(str(ans))):
            num = ans % 10
            ans //= 10
            dummy.next = ListNode(num)
            dummy = dummy.next
        
        return head.next