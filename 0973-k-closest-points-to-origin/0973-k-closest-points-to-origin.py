import heapq
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = [(x**2 + y**2, [x, y]) for x, y in points]
        heapq.heapify(heap)

        ans = []
        for _ in range(k):
            ans.append(heapq.heappop(heap)[1])

        return ans