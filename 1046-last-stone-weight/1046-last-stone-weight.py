import heapq
class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)
        while len(stones) > 1:
            first = heapq.heappop(stones)
            second = heapq.heappop(stones)
            if first != second:
                diff = abs(first-second)
                heapq.heappush(stones, -diff)
        if not stones:
            return 0
        return -stones[0] 