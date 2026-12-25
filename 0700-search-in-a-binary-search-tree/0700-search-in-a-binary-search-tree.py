# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        curr = root
        while curr.val != val:
            if curr.val < val:
                if not curr.right:
                    return None
                curr = curr.right
            elif curr.val > val:
                if not curr.left:
                    return None
                curr = curr.left
        return curr
        


        # queue = deque()
        # queue.append(root)
        # while queue:
        #     curr = queue.popleft()
        #     if curr.val == val:
        #         return curr
        #     if curr.left:
        #         queue.append(curr.left)
        #     if curr.right:
        #         queue.append(curr.right)
        # return None