# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        if not preorder:
            return None
        root = preorder[0]
        idx = inorder.index(root)
        left = self.buildTree(preorder[1:idx+1], inorder[:idx])
        right = self.buildTree(preorder[idx+1:], inorder[idx+1:])
        return TreeNode(root, left, right)
