import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.h = []
        self.k = k
        for n in nums:
            if len(self.h) >= k:
                heapq.heappushpop(self.h, n)
            else:
                heapq.heappush(self.h, n)

    def add(self, val: int) -> int:
        if len(self.h) >= self.k:
            heapq.heappushpop(self.h, val)
        else:
            heapq.heappush(self.h, val)
        
        return self.h[0]
    
