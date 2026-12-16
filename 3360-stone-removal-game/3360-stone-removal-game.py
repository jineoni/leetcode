class Solution:
    def canAliceWin(self, n: int) -> bool:
        for i in range(10, 0, -1):
            n -= i
            if n < 0:
                if i % 2:
                    return True
                else:
                    return False