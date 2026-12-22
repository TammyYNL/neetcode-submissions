class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        num_points = len(points)
        visited = set()
        total_cost = 0
        minHeap = [[0,0,0]]

        def cal_cost(start, end):
            startX, startY = points[start]
            endX, endY = points[end]
            return abs(startX - endX) + abs(startY - endY)

        def add_to_heap(start):
            for end in range(num_points):
                if end in visited:
                    continue
                heapq.heappush(minHeap, [cal_cost(start,end), start, end])

        while len(visited) < num_points:
            cost, start, end = heapq.heappop(minHeap)
            if end in visited:
                continue
            visited.add(end)
            add_to_heap(end)
            total_cost += cost
        
        return total_cost
