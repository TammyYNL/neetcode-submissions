class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # build adj list
        adj = [{} for _ in range(n)]
        for from_i, to_i, price_i in flights:
            adj[from_i][to_i] = price_i
         
        # minHeap
        # cost, flight_used, from, to
        minHeap = [(0, 0, src, src)]
        # visited state
        visited = set()

        while minHeap:
            # base
            # iteration
            cost, flight_used, from_airport, to_airport = heapq.heappop(minHeap)
            if (to_airport, flight_used) in visited:
                continue

            if to_airport == dst:
                return cost

            visited.add((to_airport, flight_used))

            if flight_used > k:
                continue
            for neighbour, price in adj[to_airport].items():
                if (neighbour, flight_used+1) in visited:
                    continue
                heapq.heappush(minHeap, (cost+price, flight_used+1, to_airport, neighbour))

        # return
        return -1