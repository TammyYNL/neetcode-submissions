class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []

        def distance(point: List[int]) -> float:
            return math.sqrt(math.pow(point[0], 2) + math.pow(point[1], 2))
        
        for point in points:
            heapq.heappush(minHeap, (distance(point), point))

        result = []
        
        for i in range(k):
            if len(minHeap) > 0:
                result.append(heapq.heappop(minHeap)[1])
            else:
                return result

        return result
