# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        if not root:
            return []
        queue = deque([(0, root)])
        ans = []
        while queue:
            level, curr = queue.popleft()
            if curr.left:
                queue.append((level+1, curr.left))
            if curr.right:
                queue.append((level+1, curr.right))
            if len(ans) > level:
                ans[level].append(curr.val)
            else:
                ans.append([curr.val])
        return ans