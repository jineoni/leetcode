class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        stack = []
        curr = root

        while curr or stack:
            # 1. 왼쪽 끝까지 이동
            while curr:
                stack.append(curr)
                curr = curr.left

            # 2. 현재 노드 방문
            curr = stack.pop()
            k -= 1

            if k == 0:
                return curr.val

            # 3. 오른쪽 서브트리로 이동
            curr = curr.right