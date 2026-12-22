import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # construct maxHeap
        # pop top 2 and compare
        maxHeap = []

        for stone in stones:
            heapq.heappush(maxHeap, -stone)
        
        while len(maxHeap) > 1:
            first = heapq.heappop(maxHeap)
            second = heapq.heappop(maxHeap)
            diff = -abs(first - second)
            if diff < 0:
                heapq.heappush(maxHeap, diff)

        if len(maxHeap) == 0:
            return 0
        
        if len(maxHeap) == 1:
            return -heapq.heappop(maxHeap)

