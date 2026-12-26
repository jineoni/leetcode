# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        queue1 = deque([p])
        queue2 = deque([q])

        while queue1 and queue2:
            curr1 = queue1.popleft()
            curr2 = queue2.popleft()

            if not curr1 and not curr2:
                continue

            if not curr1 or not curr2 or curr1.val != curr2.val:
                return False

            queue1.append(curr1.left)
            queue2.append(curr2.left)
            queue1.append(curr1.right)
            queue2.append(curr2.right)
            
            # if curr1.left:
            #     queue1.append(curr1.left)
            # if curr2.left:
            #     queue2.append(curr2.left)
            # if curr1.right:
            #     queue1.append(curr1.right)
            # if curr2.right:
            #     queue2.append(curr2.right)
        
        if queue1 or queue2:
            return False
        
        return True