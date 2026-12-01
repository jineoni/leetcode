class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        # flat = [x for row in matrix for x in row]
        # left, right = 0, len(flat)-1

        r, c = len(matrix), len(matrix[0])
        left, right = 0, r*c-1

        while left <= right:
            mid = (left+right)//2
            row = mid//c
            col = mid%c
            if matrix[row][col] == target:
                return True
            elif matrix[row][col] > target:
                right = mid - 1
            else:
                left = mid + 1
        return False
