import heapq
import math 
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        n = 0
        
        for x, y in points:
            ed = -(math.sqrt((0 - x)**2 + (0 - y)**2))
            heapq.heappush(h, [ed, [x, y]])
            n += 1
            if n > k:
                heapq.heappop(h)
                n -= 1

        res = []
        for ed, cords in h:
            res.append(cords)

        return res   