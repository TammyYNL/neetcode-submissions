class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        num_points = len(points)
        visited = set()
        total_cost = 0
        minHeap = []

        def cal_cost(start, end):
            startX, startY = points[start]
            endX, endY = points[end]
            return abs(startX - endX) + abs(startY - endY)

        def add_to_heap(start):
            for end in range(num_points):
                if end == start:
                    continue
                if end in visited:
                    continue
                heapq.heappush(minHeap, [cal_cost(start,end), start, end])
        
        add_to_heap(0)
        visited.add(0)

        while len(visited) < num_points:
            cost, start, end = heapq.heappop(minHeap)
            if end in visited:
                continue
            add_to_heap(end)
            visited.add(end)
            total_cost += cost
        
        return total_cost
