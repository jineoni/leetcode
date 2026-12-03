# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

# [2,2,4,5,4] None [2,4,5,4]
# [2,4,5,4] None [2,2,4,5,4]

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        curA = headA
        curB = headB
        while True:
            if curA is curB:
                return curA
            if curA is None:
                curA = headB
            else:
                curA = curA.next
            if curB is None:
                curB = headA
            else:
                curB = curB.next


        # sizeA = 0
        # curA = headA
        # while curA:
        #     sizeA += 1
        #     curA = curA.next
        
        # sizeB = 0
        # curB = headB
        # while curB:
        #     sizeB += 1
        #     curB = curB.next
        
        # curA = headA
        # curB = headB
        # if sizeA > sizeB:
        #     for _ in range(sizeA-sizeB):
        #         curA = curA.next
        # elif sizeB > sizeA:
        #     for _ in range(sizeB-sizeA):
        #         curB = curB.next
        
        # while curA:
        #     if curA is curB:
        #         return curA
        #     curA = curA.next
        #     curB = curB.next

        # return None

        # curA = headA
        # while curA:
        #     curB = headB
        #     while curB:
        #         if curA is curB:
        #             return curA
        #         curB = curB.next
        #     curA = curA.next
        # return None
        