# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        stack = [(root, str(root.val))]
        ans = []
        while stack:
            curr, path = stack.pop()
            if curr.left or curr.right:
                if curr.left:
                    stack.append((curr.left, path + "->" + str(curr.left.val)))
                if curr.right:
                    stack.append((curr.right, path + "->" + str(curr.right.val)))
            else:
                ans.append(path)
        return ans
