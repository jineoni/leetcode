from collections import Counter
import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        cnt = Counter(nums)
        cnt.most_common()

        heap = []
        for key, value in cnt.items():
            heapq.heappush(heap, (-value, key))
        
        ans = []
        for _ in range(k):
            value, key = heapq.heappop(heap)
            ans.append(key)
        
        return ans
        