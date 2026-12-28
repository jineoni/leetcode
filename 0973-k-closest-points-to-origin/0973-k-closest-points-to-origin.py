import heapq
import math
class Solution:
    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = []
        for i in range(len(points)):
            dist = math.sqrt(points[i][0]**2 + points[i][1]**2)
            heapq.heappush(heap, (dist, points[i]))
        ans = []
        for i in range(k):
            ans.append(heapq.heappop(heap)[1])
        return ans