# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False
        stack = [(root, root.val)]
        while stack:
            curr, total = stack.pop()
            if curr.left:
                ltotal = total + curr.left.val
                stack.append((curr.left, ltotal))
            if curr.right:
                rtotal = total + curr.right.val
                stack.append((curr.right, rtotal))
            if not curr.left and not curr.right:
                if total == targetSum:
                    return True
        return False
