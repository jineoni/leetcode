# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque

class Solution:
    def isSameTree(self, tree1, tree2):
        if not tree1 or not tree2:
            return tree1 == tree2
        return tree1.val == tree2.val and self.isSameTree(tree1.left, tree2.left) and self.isSameTree(tree1.right, tree2.right)
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        queue = deque([root])
        while queue:
            curr = queue.popleft()
            subtree = self.isSameTree(curr, subRoot)
            if subtree:
                return True
            if curr.left:
                queue.append(curr.left)
            if curr.right:
                queue.append(curr.right)
        return False