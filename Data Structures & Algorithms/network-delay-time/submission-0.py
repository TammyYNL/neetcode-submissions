class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        # build adj list
        adj = {i: [] for i in range(1, n+1)}
        for (u,v,t) in times:
            adj[u].append((v,t))

        # init minHeap, distance dict
        minHeap = []
        distances = {}
        heapq.heappush(minHeap, (0, k))
        maxDistance = 0

        # until minHeap empty
        while minHeap:
            distance, node = heapq.heappop(minHeap)
            if node in distances:
                continue
            distances[node] = distance
            maxDistance = max(distance, maxDistance)

            for v,t in adj[node]:
                if v in distances:
                    continue
                vDistance = distance + t
                heapq.heappush(minHeap, (vDistance, v))

        # result result
        if len(distances) < n:
            return -1
        return maxDistance
