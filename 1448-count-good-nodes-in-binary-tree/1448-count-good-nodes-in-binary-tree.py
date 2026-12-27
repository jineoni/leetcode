# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        stack = [(root.val, root)]
        cnt = 0
        while stack:
            maximum, curr = stack.pop()
            if curr.left:
                stack.append((max(maximum, curr.left.val), curr.left))
            if curr.right:
                stack.append((max(maximum, curr.right.val), curr.right))
            if maximum <= curr.val:
                cnt += 1
        return cnt
            