import heapq
import math 
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        
        for x, y in points:
            ed = -(math.sqrt((0 - x)**2 + (0 - y)**2))
            heapq.heappush(h, [ed, [x, y]])
            if len(h) > k:
                heapq.heappop(h)

        res = [cords for ed, cords in h]

        return res   