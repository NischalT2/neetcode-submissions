import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        
        for x, y in points:
            ed = -(x**2 + y**2)
            heapq.heappush(h, [ed, [x, y]])
            if len(h) > k:
                heapq.heappop(h)

        res = [cords for ed, cords in h]

        return res   