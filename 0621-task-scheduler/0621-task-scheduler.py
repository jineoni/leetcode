import heapq
from collections import Counter

class Solution:
    def leastInterval(self, tasks: list[str], n: int) -> int:
        cnt = Counter(tasks)
        heap = [-v for v in cnt.values()]
        heapq.heapify(heap)
        ans = 0

        while heap:
            temp = []
            intervals = min(len(heap), n+1)
            for _ in range(intervals):
                freq = heapq.heappop(heap)
                if freq < -1:
                    temp.append(freq+1)
            for t in temp:
                heapq.heappush(heap, t)
            ans += n+1 if heap else intervals
            
        return ans
            